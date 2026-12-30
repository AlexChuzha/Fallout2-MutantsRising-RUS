"""Independent checks for message identity, formatting, timings, disk layout and packaging."""
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from resources import MR, ROOT, MOD, TEXT, MSG, CUT, TECH, dat, keyed, normalize, decode, recovered_cuts, MOVIE_ALIASES

OUT = ROOT / 'build/mr_ru'
REPORTS = ROOT/'reports'
widths = json.loads((ROOT/'ru/font101.json').read_text('utf8'))
tokens = re.compile(rb'%[ds%]|\\n|\*\*END-(?:DISK|PAR)\*\*')
originals = {p.relative_to(MOD):p.read_bytes() for p in TEXT.rglob('*')
             if p.is_file() and (p.suffix.lower()=='.msg' and p.name.lower() not in TECH or
                                 p.parent.name=='cuts' and p.suffix.lower() in ['.sve','.txt'])}
for name in ['ce.dat','f2_res.dat']:
    for path,b in dat(MR/name):
        if path.endswith('.msg'):
            originals[Path(path)]=b
expected=set(originals)|{Path('text/english/CREDITS.TXT'),Path('text/english/QUOTES.txt')}
expected.update(p.relative_to(MOD) for p in (MOD/'premade').glob('*.bio'))
cuts = Path('text/english/cuts')
recovered = {cuts/name: source for name, source in recovered_cuts()}
aliases = {cuts/new: cuts/old for new, old in MOVIE_ALIASES.items()}
generated = set(recovered) | set(aliases)
actual={p.relative_to(OUT) for p in OUT.rglob('*') if p.is_file()}
stats=Counter()
fingerprints={}
index=[]


def check(ok, *message):
    if not ok:
        raise ValueError(message)


def verify():
    check(not generated & expected, 'conflicting subtitle sources')
    check((expected | generated)==actual,'file set',(expected | generated)^actual)
    for path, ref in aliases.items():
        check((OUT/path).read_bytes()==(OUT/ref).read_bytes(), path, ref, 'subtitle alias')
    for path, src in recovered.items():
        target = (OUT/path).read_bytes()
        check([n for n, s, _ in CUT.findall(target) if s] ==
              [n for n, s, _ in CUT.findall(src) if s], path, 'recovered timing')
        check(not re.search(rb'[\x80-\xbf]', target), path, 'font')
        voice = Path('sound/speech/narrator') / (path.stem + '.acm')
        fingerprints[voice.as_posix()] = hashlib.sha256((MOD/voice).read_bytes()).hexdigest()
    stats['recovered_txt'] = len(recovered)
    stats['movie_aliases'] = len(aliases)
    reviewed = {kind: json.loads((ROOT/'ru'/file).read_text('utf8'))
                for kind, file in [('dialog', 'reviewed.json'), ('game', 'reviewed_game.json')]}
    variants = {(file, i, src): text for file, i, src, text in
                json.loads((ROOT/'ru/variants.json').read_text('utf8'))}
    for path in sorted(expected-originals.keys()):
        src = (MOD/path).read_bytes()
        dst = (OUT/path).read_bytes()
        fingerprints[path.as_posix()] = hashlib.sha256(src).hexdigest()
        check(dst.strip() and not re.search(rb'[\x80-\xbf]', dst),path,'font')
        dst.decode('cp1251')
        if path.name.lower() == 'credits.txt':
            check([x[:1] if x.startswith((b'@',b'#')) else b'' for x in src.splitlines()] ==
                  [x[:1] if x.startswith((b'@',b'#')) else b'' for x in dst.splitlines()],path,'credit headings')
        stats['extra_files'] += 1
    for path,b in sorted(originals.items()):
        t=(OUT/path).read_bytes()
        fingerprints[path.as_posix()]=hashlib.sha256(b).hexdigest()
        if path.suffix.lower()=='.msg':
            check(path.name in reviewed.get(path.parent.name, {}), path, 'unreviewed source')
            before=MSG.findall(b)
            after=MSG.findall(t)
            check(len(before)==len(after),path)
            check([x[:2] for x in before]==[x[:2] for x in after],path,'ids/voices')
            stats['msg_files']+=1
            stats['msg_entries']+=len(after)
            if path.parent.name=='dialog':
                stats['dialog_files']+=1
                info={int(i):s.decode('cp1251') for i,_,s in after}
                index.append([path.name]+[info.get(n,'').replace('\n',' ') for n in (100,101,102)])
            kind = path.parent.name
            if path.name in reviewed.get(kind, {}):
                check(reviewed[kind].pop(path.name)==fingerprints[path.as_posix()],path,'source changed, review again')
                edits=keyed(ROOT/'ru/edits'/kind/(path.stem.lower()+'.txt'))
                lines = {}
                if path.name.lower() == 'pipboy.msg':
                    check(all(i < 1000 for i in edits), path, 'move disk text to letters.txt')
                    lines = keyed(ROOT/'ru/letters.txt')
                    check(all(i >= 1000 for i in lines), path, 'non-disk ID in letters.txt')
                    edits.update(lines)
                    for i, _, x in before:
                        if x.strip() in (b'**END-PAR**', b'**END-DISK**'):
                            check(int(i) not in edits, path, i, 'marker inside edits')
                            edits[int(i)] = x.strip().decode('ascii')
                if path.name.lower() == 'editor.msg':
                    marker = next(x.strip() for i, _, x in before if int(i) == 1012)
                    check(1012 not in edits and marker.endswith(b"DON'T TRANSLATE THIS"),
                          path, 'editor marker')
                    edits[1012] = marker.decode('ascii')
                ids={int(i) for i,_,s in before if s.strip()}
                check(ids==edits.keys(),path,'reviewed IDs',ids^edits.keys())
                for (i,_,x),(_,_,y) in zip(before,after):
                    if not x.strip():
                        continue
                    value=edits[int(i)]
                    name = path.stem.lower()
                    variant = (name if kind == 'dialog' else f'{kind}/{name}', int(i), decode(x.strip()))
                    value=variants.pop(variant, value)
                    body=normalize(value).encode('cp1251')
                    # В Пип-Бое русская строка целиком занимает свой ряд, без
                    # отступов от старой английской вёрстки. См. build.replace_field.
                    expected_body = body if int(i) in lines else (
                        x[:len(x)-len(x.lstrip())]+body+x[len(x.rstrip()):])
                    if name == 'combat' and int(i) >= 5000:
                        expected_body = body
                    if (name, int(i)) in (('proto', 546), ('proto', 547), ('editor', 611)):
                        expected_body = b' ' + body + b' '
                    if name == 'editor':
                        widths_by_id = dict(enumerate(
                            [20,18,16,20,18,20,20,18,21,20,18,21,20,18,20,18,20,18], 624))
                        widths_by_id[648] = 19
                        if int(i) in widths_by_id:
                            expected_body = body.rjust(widths_by_id[int(i)])
                        if int(i) == 0 and x.lstrip().split(b':')[0] not in (b'Name', b'Level'):
                            expected_body = b' ' * (19 - body.index(b':')) + body
                    check(y==expected_body,
                          path,i,'reviewed translation or edge whitespace')
                    stats[f'reviewed_{kind}_entries']+=1
                stats[f'reviewed_{kind}_files']+=1
            for (i,v,x),(_,_,y) in zip(before,after):
                check(tokens.findall(x)==tokens.findall(y),path,i,'placeholders')
                check(bool(x.strip())==bool(y.strip()),path,i,'empty')
                check(len(y)<1024,path,i,'size')
                check(not re.search(rb'[\x80-\xbf]',y),path,i,'font',y[:40])
                y.decode('cp1251')
                stats['voice_ids']+=int(bool(v))
                stats['placeholders']+=len(tokens.findall(x))
                if path.stem.lower()=='pipboy' and int(i)>=1000:
                    width=sum(widths[c] for c in y)
                    check(width<=350,'Pip-Boy line',i,width)
                    stats['max_disk_width']=max(width,stats['max_disk_width'])
                    stats['holodisks']+=int(y==b'**END-DISK**')
                if path.stem.lower()=='quests':
                    stats['quests']+=1
        else:
            src=b.splitlines()
            dst=t.splitlines()
            check(len(src)==len(dst),path,'subtitle count')
            for x,y in zip(src,dst):
                check(re.match(rb'^\s*(?:\d+:)?',x)[0]==re.match(rb'^\s*(?:\d+:)?',y)[0],path,'subtitle timing')
                check(bool(x.strip())==bool(y.strip()),path,'subtitle gap')
                check(not re.search(rb'[\x80-\xbf]',y),path,'font')
                y.decode('cp1251')
            stats[path.suffix.lower()+'_files']+=1
    # Ключи TXT могут совпадать у совершенно разных историй (например, NAR_MO1).
    scenes = json.loads((ROOT/'ru/reviewed_scenes.json').read_text('utf8'))
    reviewed_files = {Path(p) for p in scenes}
    subtitles = {p for p in expected if p.suffix.lower() != '.msg'}
    check(subtitles == {p for p in reviewed_files if p.suffix.lower() in {'.txt', '.sve', '.bio'}
                        and p.parent != Path('data')}, 'scene coverage')
    for filename, digest in scenes.items():
        path = Path(filename)
        actual_hash = fingerprints.get(filename)
        if actual_hash is None:
            actual_hash = hashlib.sha256((MOD/path).read_bytes()).hexdigest()
        check(actual_hash == digest, filename, 'source changed, review scene again')
    stats['reviewed_scenes_files'] = len(subtitles)
    stats['reviewed_scenes_references'] = len(scenes) - len(subtitles)
    for kind, pending in reviewed.items():
        check(not pending,'missing reviewed files',kind,sorted(pending))
    check(not variants,'missing reviewed variants',sorted(variants))
    check(stats['holodisks']==21 and stats['quests']==179,'version?')
    REPORTS.mkdir(exist_ok=True)
    import csv
    with (REPORTS/'dialog.tsv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp,delimiter='\t')
        w.writerow(['Файл','100','101','102'])
        w.writerows(index)
    (REPORTS/'sources.json').write_text(json.dumps(fingerprints,indent=1),encoding='utf8')
    (REPORTS/'verification.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
    print(dict(stats))
    if '--zip' in sys.argv:
        archive=ROOT/'build/MutantsRising-RU.zip'
        with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
            for path in sorted(actual):
                z.write(OUT/path,'mods/mr_ru/'+path.as_posix())
            z.write(ROOT/'INSTALL.md','INSTALL.md')
        with zipfile.ZipFile(archive) as z:
            check(z.testzip() is None and len(z.namelist())==len(actual)+1,'zip')
            for path in actual:
                check(z.read('mods/mr_ru/'+path.as_posix())==(OUT/path).read_bytes(),path,'zip contents')
            check(z.read('INSTALL.md')==(ROOT/'INSTALL.md').read_bytes(),'zip instructions')
        print(archive,archive.stat().st_size)


if __name__=='__main__':
    verify()
