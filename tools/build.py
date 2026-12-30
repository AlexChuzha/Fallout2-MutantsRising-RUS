"""Build the text-only overlay. No network, MT runtime or game installation required."""
from collections import Counter
import csv
import json
import re
from resources import MR, ROOT, MOD, TEXT, MSG, CUT, decode, files, dat, keyed, normalize, recovered_cuts, MOVIE_ALIASES

RU = ROOT/'ru'
# Повторы ID различаем по исходному тексту. У диалогов ключом служит
# имя файла, у игровых таблиц — game/имя, чтобы исключить совпадение имён.
VARIANTS = {(file, i, src): text for file, i, src, text in
            json.loads((RU/'variants.json').read_text('utf8'))}
OUT = ROOT/'build/mr_ru'
REPORTS = ROOT/'reports'
TOKENS = re.compile(r'%[ds%]|\\n|\*\*END-[A-Z]+\*\*')
EDITS = {(path.parent.name,path.stem,n):s for path in (RU/'edits').glob('*/*.txt') for n,s in keyed(path).items()}


def add_scene(name, number, value):
    key = ('cuts', name, number)
    if key in EDITS or not value.strip():
        raise ValueError(('Invalid or duplicate subtitle', key))
    EDITS[key] = value


for source, prefix in [('endings.txt', 'mr_'), ('legacy_cuts.txt', '')]:
    for row in (RU/source).read_text('utf8').splitlines():
        code, values = row.split(' ',1)
        for pos,value in enumerate(values.split('|'),1):
            add_scene(prefix+code.lower(), pos, value)
for row in (RU/'movies.txt').read_text('utf8').splitlines():
    if row.startswith('['):
        names=row[1:-1].split()
    else:
        cue, value = row.split(' ',1)
        for name in names:
            add_scene(name+'.sve', int(cue), value)
SEEN = set()
COUNTS = Counter()
REVIEW = []
BILINGUAL = []
INDEX = []
WIDTHS = json.loads((RU/'font101.json').read_text('utf8'))
# В голодисках каждый ID занимает одну экранную строку. Не переносить заново:
# даты, подписи, списки и начало абзаца выровнены вручную. Маркеры берём из MSG.
DISKS = keyed(RU/'letters.txt')
for i, line in DISKS.items():
    key = ('game', 'pipboy', i)
    if i < 1000 or key in EDITS:
        raise ValueError(('letters.txt', i))
    EDITS[key] = line


def choose(path,n,s):
    key = path.parent.name.lower(),path.stem.lower(),n
    if path.suffix.lower()=='.sve':
        key='cuts',path.name.lower(),n
        if key not in EDITS:
            raise ValueError(f'No subtitle for {key}')
    name = key[1]
    if not s or TOKENS.fullmatch(s) or "DON'T TRANSLATE THIS" in s:
        return s, 'fixed'
    if key in EDITS:
        variant = (name if key[0] == 'dialog' else f'{key[0]}/{name}', n, s)
        if variant in VARIANTS:
            return VARIANTS.pop(variant), 'author'
        SEEN.add(key)
        return EDITS[key], 'author'
    raise ValueError(f'Нет перевода для {key}')


def report(path,n,s,t,kind):
    COUNTS[kind]+=1
    BILINGUAL.append([path.relative_to(TEXT).as_posix(),n,kind,s,t])
    if kind=='fixed':
        return
    reasons=[]
    if not re.search('[а-яА-Я]',t) and re.search('[a-zA-Z]{2}',s):
        reasons.append('латиница')
    if path.stem.lower()=='pipboy' and n>=1000 and sum(WIDTHS[z] for z in t.encode('cp1251'))>350:
        reasons.append('ширина')
    if len(t)>700:
        reasons.append('длина')
    if reasons:
        REVIEW.append([path.relative_to(TEXT).as_posix(),n,','.join(reasons),s,t])


def replace_field(path,n,raw):
    if not raw.strip():
        COUNTS['fixed'] += 1
        return raw
    s=decode(raw.strip())
    t,kind=choose(path,n,s)
    t=normalize(t)
    report(path,n,s,t,kind)
    if TOKENS.findall(s)!=TOKENS.findall(t) or re.search('[{}]',t) or not t:
        raise ValueError((path,n,s,t))
    if path.stem.lower()=='pipboy' and n>=1000 and n in DISKS:
        return t.encode('cp1251')
    body = t.encode('cp1251')
    name = path.stem.lower()
    if name == 'combat' and n >= 5000:
        # Движок дописывает продолжение прямо за числом урона.
        return body
    if name == 'editor':
        # Колонки текстового личного дела. Двоеточия на 20, 42 и 67.
        widths = {624:20, 625:18, 626:16, 627:20, 628:18, 629:20,
                  630:20, 631:18, 632:21, 633:20, 634:18, 635:21,
                  636:20, 637:18, 638:20, 639:18, 640:20, 641:18, 648:19}
        if n in widths:
            return body.rjust(widths[n])
        if n == 0 and b' 00 ' in raw and not s.startswith(('Name:', 'Level:')):
            return body.rjust(len(body) + 19 - body.index(b':'))
        if n == 611:
            return b' ' + body + b' '
    if name == 'proto' and n in (546, 547):
        return b' ' + body + b' '
    return raw[:len(raw)-len(raw.lstrip())]+body+raw[len(raw.rstrip()):]


def process(path,b,regex,k):
    idx=0
    before=COUNTS.copy()
    def change(m):
        nonlocal idx
        idx+=1
        n=int(m[1]) if k==3 else idx
        if path.suffix.lower()=='.sve' and m[k].strip():
            n=int(m[1].strip().rstrip(b':'))
        output=replace_field(path,n,m[k])
        a=m.start(k)-m.start()
        return m[0][:a]+output+m[0][a+len(m[k]):]
    new=regex.sub(change,b)
    # Compare every byte outside the translated field, including duplicate IDs,
    # dated comments, voice references, line endings and subtitle cues.
    def skeleton(data):
        return regex.sub(lambda x:x[0][:x.start(k)-x.start()]+b'!'+x[0][x.end(k)-x.start():],data)
    if skeleton(new)!=skeleton(b):
        raise ValueError('structure '+str(path))
    if k==3 and any(len(x[2])>=1024 for x in MSG.findall(new)):
        raise ValueError('oversize '+str(path))
    output=OUT/path.relative_to(MOD)
    output.parent.mkdir(exist_ok=True,parents=True)
    output.write_bytes(new)
    diff=COUNTS-before
    INDEX.append([path.relative_to(TEXT).as_posix(),idx]+[diff[key] for key in ['author','term','base','mt','fixed']])


def main():
    REPORTS.mkdir(exist_ok=True)
    for path,regex,k in files():
        process(path,path.read_bytes(),regex,k)
    for path in sorted((TEXT/'cuts').glob('*.sve')):
        process(path,path.read_bytes(),CUT,2)
    for name, data in recovered_cuts():
        process(TEXT/'cuts'/name, data, CUT, 2)
    cuts = OUT/'text/english/cuts'
    for alias, original in MOVIE_ALIASES.items():
        if (TEXT/'cuts'/alias).exists():
            raise ValueError(('New movie subtitles in original', alias))
        (cuts/alias).write_bytes((cuts/original).read_bytes())
    for name in ['ce.dat','f2_res.dat']:
        for filename,b in dat(MR/name):
            if filename.endswith('.msg'):
                process(MOD/filename,b,MSG,3)
    for path in (RU/'static').rglob('*'):
        if path.is_file():
            out=OUT/path.relative_to(RU/'static')
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_bytes(normalize(path.read_text('utf8')).encode('cp1251'))
    credits = (TEXT/'CREDITS.TXT').read_bytes().splitlines(keepends=True)
    # Четыре связки между именами авторов не имеют маркера шрифта.
    plain = {117:b'Jesterka and', 119:b'the BGE team', 127:b'and the', 504:b'of Marc Graue Studios'}
    for i, t in keyed(RU/'credits.txt').items():
        line = credits[i].rstrip(b'\r\n')
        marker = line[:1] if line.startswith((b'#', b'@')) else b''
        if not marker and plain.get(i) != line.strip():
            raise ValueError(f'credits {i}')
        credits[i] = marker + normalize(t).encode('cp1251') + credits[i][len(line):]
    (OUT/'text/english/CREDITS.TXT').write_bytes(b''.join(credits))
    if VARIANTS:
        raise ValueError(f'Unused MSG variants: {VARIANTS.keys()}')
    if EDITS.keys()-SEEN:
        raise ValueError(EDITS.keys()-SEEN)
    for filename, rows, header in [('bilingual',BILINGUAL,['Файл','ID','Источник','Оригинал','Перевод']),
            ('review',REVIEW,['Файл','ID','Проверить','Оригинал','Перевод']),
            ('files',INDEX,['Файл','Записей','Редактура','Словарь','Fallout 2','Автоперевод','Служебное'])]:
        with (REPORTS/(filename+'.tsv')).open('w',encoding='utf-8-sig',newline='') as fp:
            writer=csv.writer(fp,delimiter='\t')
            writer.writerow(header)
            writer.writerows(rows)
    print(len(INDEX),COUNTS)
    print(len(REVIEW),Counter(x for row in REVIEW for x in row[2].split(',')))


if __name__=='__main__':
    main()
