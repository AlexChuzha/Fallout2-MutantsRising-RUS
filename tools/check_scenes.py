"""Проверка вычитанных сцен и отчёты для сверки с игрой. Запуск после build.py."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from check_text import problems
from resources import MR, ROOT, MOD, TEXT, CUT, normalize, decode, keyed, read_list, recovered_cuts, MOVIE_ALIASES

RU = ROOT/'ru'
OUT = ROOT/'build/mr_ru'
REPORTS = ROOT/'reports'
CUTS = Path('text/english/cuts')
FONTS = {n: json.loads((RU/f'font{n}.json').read_text('utf8')) for n in (101, 103, 104)}
# Длины в кадрах и частота кадров MVE в версии 1.0.1 (ffprobe).
MOVIES = {'intro': (2, 358, 15625/651), 'elko': (3, 2398, 125000/4171),
          'elko_attack_m': (7, 2752, 25), 'elko_attack_f': (8, 2752, 25),
          'warmovie': (17, 2518, 25)}
stats = Counter()


def check(ok, *message):
    if not ok:
        raise ValueError(message)


def report(name, header, rows):
    with (REPORTS/f'{name}.tsv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(header)
        writer.writerows(rows)


def validate(name, i, src, ru):
    notes = list(problems(name, i, src, ru))
    check(not notes, name, i, notes, ru)
    check(not re.search(rb'[\x80-\xbf]', ru.encode('cp1251')), name, i, 'font')


def width(raw, font=101):
    return sum(FONTS[font][c] for c in raw)


def wrap(raw):
    # Оценка по целым словам для ширины 540, без переноса внутри слова.
    line, lines = b'', 1
    for word in raw.split():
        check(width(word) <= 540, 'word too wide', word)
        candidate = line + b' ' + word if line else word
        if width(candidate) > 540:
            lines += 1
            line = word
        else:
            line = candidate
    return lines


def check_movies():
    for path in ['ddraw.ini', 'data/config/game#patch.cfg']:
        lines = (MR/path).read_text('latin1').lower().splitlines()
        for name, (slot, _, _) in MOVIES.items():
            # game#patch.cfg оставляет слот 2 со штатным именем intro.mve.
            if slot == 2 and path != 'ddraw.ini' and not any(l.startswith('movie2=') for l in lines):
                continue
            check(f'movie{slot}={name}.mve' in lines, path, slot, name)
    aliases = {Path(v).stem: Path(k).stem for k, v in MOVIE_ALIASES.items()}
    for new, old in MOVIE_ALIASES.items():
        check((OUT/CUTS/new).read_bytes() == (OUT/CUTS/old).read_bytes(), new)
    for name in MOVIES:
        check((MOD/f'art/cuts/{name}.mve').is_file(), name)
    return aliases


def check_cuts():
    aliases = check_movies()
    expected = {}
    for file, prefix in [('endings.txt', 'mr_'), ('legacy_cuts.txt', '')]:
        for row in (RU/file).read_text('utf8').splitlines():
            name, values = row.split(' ', 1)
            key = prefix + name.lower() + '.txt'
            check(key not in expected, key, 'duplicate')
            expected[key] = dict(enumerate(values.split('|'), 1))
    expected['quietnar.txt'] = keyed(RU/'edits/cuts/quietnar.txt')
    for row in (RU/'movies.txt').read_text('utf8').splitlines():
        if row.startswith('['):
            names = [name+'.sve' for name in row.strip('[]').split()]
            for name in names:
                check(name not in expected, name)
                expected[name] = {}
        else:
            frame, s = row.split(' ', 1)
            for name in names:
                check(int(frame) not in expected[name], name, frame)
                expected[name][int(frame)] = s
    sheets = {}
    with (REPORTS/'bilingual.tsv').open(encoding='utf-8-sig', newline='') as stream:
        for path, index, mode, en, ru in csv.reader(stream, delimiter='\t'):
            if path.startswith('cuts/'):
                key = Path(path).name.lower(), int(index)
                check(mode == 'author' and key not in sheets, key, mode)
                sheets[key] = en, ru
    originals = {p.name.lower(): p.read_bytes() for p in (TEXT/'cuts').iterdir()
                 if p.suffix.lower() in ('.txt', '.sve')}
    recovered = dict(recovered_cuts())
    check(not originals.keys() & recovered.keys(), 'overlap')
    originals.update(recovered)
    check(expected.keys() == originals.keys(), 'scene list', expected.keys() ^ originals.keys())
    txt, sve, endings = [], [], defaultdict(list)
    for filename, src in sorted(originals.items()):
        name = Path(filename).stem
        video = filename.endswith('.sve')
        movie = aliases.get(name, name)
        meta = MOVIES.get(movie) if video else None
        stats['sve' if video else 'txt'] += 1
        target = (OUT/CUTS/filename).read_bytes()
        rows = target.splitlines(keepends=True)
        check(len(rows) == len(src.splitlines()), filename)
        translated = expected[filename]
        last = -1
        for i, (raw, actual) in enumerate(zip(src.splitlines(keepends=True), rows), 1):
            prefix, field, spaces = CUT.match(raw).groups()
            n = int(prefix.strip().rstrip(b':')) if video and prefix.strip() else i
            s = normalize(translated.pop(n)) if field else ''
            check(actual == raw[:len(prefix)] + s.encode('cp1251') + raw[len(prefix)+len(field):],
                  filename, i, 'text, timing or spacing')
            if field:
                en = decode(field)
                check(sheets.pop((filename, n)) == (en, s), filename, n, 'bilingual')
                validate(name, n, en, s)
            if video and prefix.strip():
                check(n > last, filename, n, 'order')
                last = n
                body = actual.partition(b':')[2].rstrip(b'\r\n')
                pixels = width(body)
                stats['cues' if s else 'pauses'] += 1
                stats['max_sve_px'] = max(stats['max_sve_px'], pixels)
                check(pixels <= 640, filename, n, pixels)
                end = int(rows[i].partition(b':')[0]) if i < len(rows) and rows[i].strip() else None
                duration = speed = ''
                if meta:
                    _, length, fps = meta
                    end = end or length
                    check(n < end <= length, filename, n, end)
                    seconds = (end - n) / fps
                    duration = round(seconds, 3)
                    speed = round(len(s) / seconds, 2)
                    stats['movie_cues' if s else 'movie_pauses'] += 1
                    stats['max_cps'] = max(stats['max_cps'], speed)
                    check(speed <= 17, filename, n, speed)
                sve.append([filename, movie+'.mve' if meta else '', n, end or '', duration, pixels, speed, s])
            elif field:
                check(not video, filename, i, 'missing frame')
                size = len(actual.rstrip(b'\r\n'))
                lines = wrap(s.encode('cp1251'))
                check(size <= 254, filename, i, size)
                stats['txt_lines'] += 1
                stats['max_txt_bytes'] = max(stats['max_txt_bytes'], size)
                stats['max_lines'] = max(stats['max_lines'], lines)
                if name.startswith('mr_'):
                    stats['ending_lines'] += 1
                    endings[name].append(s)
                txt.append([filename, i, prefix.strip().decode('ascii'), size, lines, en, s])
        check(not translated, filename, 'unmatched', translated)
    check(not sheets, 'extra bilingual keys', list(sheets)[:5])
    report('scenes', ['TXT', 'Строка', 'Метка', 'Байт с меткой', 'Строк при 540 px (оценка)',
                      'Оригинал или расшифровка', 'Перевод'], txt)
    report('subtitles', ['SVE', 'Ролик MR', 'С кадра', 'До кадра', 'Секунды', 'Пиксели',
                         'Знаков/с', 'Перевод'], sve)
    return endings, {Path(p).stem for p in recovered}


def rules(name):
    for line in (MOD/f'data/{name}.txt').read_text('latin1').splitlines():
        content = line.partition('#')[0].strip()
        if content:
            yield [s.strip().lower() for s in content.split(',')]


def check_endings(endings, recovered):
    # Только прямые присваивания двух констант. Само совпадение не доказывает
    # достижимость ветки. Условия и переходы проверяются отдельно по скрипту.
    script = (MOD/'scripts/MORI5.int').read_bytes()
    writes = defaultdict(list)
    for m in re.finditer(rb'\xc0\x01\0\0(..)\xc0\x01\0\0(..)\x80\xc6', script, re.S):
        var, value = (int.from_bytes(b, 'big') for b in m.groups())
        if 1400 <= var <= 1417:
            writes[var, value].append(hex(m.start()))
    variables = (MOD/'data/vault13.gam').read_text('latin1')
    names = {int(n): s for s, n in re.findall(r'^(GVAR_ENDGAME_MOVIE_\w+).+?\((\d+)\)', variables, re.M)}
    images = read_list(MOD/'art/intrface/intrface.lst')
    rows, seen, missing = [], set(), set()

    def add(key, var='', value='', art=''):
        check(key in endings and key not in seen, key)
        seen.add(key)
        check((MOD/f'sound/speech/narrator/{key}.acm').is_file(), key, 'voice')
        addresses = writes.pop((var, value), [])
        if var and not addresses:
            missing.add(key)
        image = images[art] if var else ''
        if var:
            check((MOD/'art/intrface'/image).is_file(), key, image)
        rows.append([key, var, names[var] if var else '', value, art, image, ', '.join(addresses),
                     'ACM' if key in recovered else 'TXT', ' '.join(endings[key])])

    for var, value, art, key in rules('endgame'):
        add(key, int(var), int(value), int(art))
    stats['rules'] = len(seen)
    stats['direct'] = len(seen) - len(missing)
    check(missing == set('mr_wo3 mr_kh4 mr_kh5 mr_kh6 mr_kh7 mr_kh8 mr_v223'.split()), missing)
    check(not writes, 'other literal assignments', writes)
    for key in sorted(endings.keys() - seen):
        add(key)
    stats['endings'] = len(rows)
    stats['by_voice'] = len(recovered)
    for *_, key in rules('enddeath'):
        check((TEXT/f'cuts/{key}.txt').is_file() and (OUT/CUTS/f'{key}.txt').is_file(), key)
        stats['death_rules'] += 1
    report('endings', ['Код', 'GVAR', 'Переменная', 'Значение', 'ID', 'Иллюстрация',
                       'Адреса в MORI5.INT', 'Источник', 'Перевод'], rows)


def check_extra():
    edits = keyed(RU/'credits.txt')
    rows = []
    for path in [*sorted((MOD/'premade').glob('*.bio')), TEXT/'QUOTES.txt', TEXT/'CREDITS.TXT']:
        rel = path.relative_to(MOD)
        raw = path.read_bytes().splitlines(keepends=True)
        dst = (OUT/rel).read_bytes()
        lines = dst.splitlines(keepends=True)
        kind = 'bio' if path.suffix.lower() == '.bio' else path.stem.lower()
        check(len(lines) == len(raw), rel, 'row count')
        if kind != 'credits':
            check(dst == normalize((RU/'static'/rel).read_text('utf8')).encode('cp1251'), rel)
        for i, (src, body) in enumerate(zip(raw, lines)):
            if kind == 'credits':
                if i in edits:
                    marker = src[:1] if src.startswith((b'@', b'#')) else b''
                    check(marker or i in (117, 119, 127, 504), i)
                    check(body == marker + normalize(edits.pop(i)).encode('cp1251') +
                          src[len(src.rstrip(b'\r\n')):], rel, i)
                else:
                    check(src == body, rel, i, 'original credit')
            check(bool(src.strip()) == bool(body.strip()), rel, i, 'gap')
            if not body.strip() or src.startswith(b';'):
                check(src.rstrip() == body.rstrip(), rel, i, 'comment')
                continue
            if kind == 'quotes':
                for token in (b'@', b'- '):
                    check(src.startswith(token) == body.startswith(token), rel, i, token)
            marked = body.startswith(b'@')
            font = 101 if kind == 'bio' else (103 if marked == (kind == 'credits') else 104)
            payload = body.rstrip(b'\r\n')
            if payload.startswith((b'@', b'#')):
                payload = payload[1:]
            pixels = width(payload, font)
            check(pixels <= (202 if kind == 'bio' else 640), rel, i, pixels)
            text = payload.decode('cp1251')
            # В оригинале строки 620–622 содержат одно посвящение. Юридический
            # текст со сдвоенными пробелами сверяется побайтно выше.
            if kind == 'credits' and 620 <= i <= 622:
                if i == 620:
                    validate(kind, i, '', ' '.join(x.decode('cp1251').strip() for x in lines[620:623]))
            elif kind != 'credits' or body != src:
                validate(kind, i, '', text)
            stats[kind] += 1
            stats['max_'+kind+'_px'] = max(stats['max_'+kind+'_px'], pixels)
            rows.append([path.name, i, font, pixels, text])
    check(not edits, 'unmatched credits', edits)
    report('scenes_extra', ['Файл', 'Строка (от 0)', 'Шрифт', 'Пиксели', 'Текст'], rows)


if __name__ == '__main__':
    check_endings(*check_cuts())
    check_extra()
    for key, value in dict(txt=192, txt_lines=435, endings=65, ending_lines=99, by_voice=4,
                           rules=62, direct=55, death_rules=17, sve=16, cues=151, pauses=26,
                           movie_cues=67, bio=46, quotes=90, credits=469).items():
        check(stats[key] == value, key, stats[key], value)
    (REPORTS/'scenes.json').write_text(json.dumps(stats, indent=2), encoding='utf8')
    print(dict(stats))
