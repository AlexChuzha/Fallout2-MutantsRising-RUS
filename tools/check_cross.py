"""Сквозные сверки после build, verify, check_text, check_names и check_scenes."""
import csv
import json
import re
import struct
from collections import Counter, defaultdict
from pathlib import Path

from resources import ROOT, MOD, normalize, read_list

REPORTS = ROOT/'reports'


def check(ok, *message):
    if not ok:
        raise ValueError(message)


def table(file):
    with file.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.reader(stream, delimiter='\t'))[1:]


def load(name):
    return table(REPORTS/f'{name}.tsv')


def save(name, header, rows):
    with (REPORTS/f'{name}.tsv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(header)
        writer.writerows(rows)


def corpus():
    db = defaultdict(dict)
    counts, kinds = Counter(), Counter()
    fields = load('bilingual')
    for file, i, _, _, t in load('scenes_extra'):
        fields.append(('extra/'+file, i, 'extra', '', t))
    for file, i, kind, en, t in fields:
        name = Path(file).stem.lower()
        # BIO combat и COMBAT.MSG, CREDITS.TXT и credits.sve — разные ресурсы.
        if file.startswith('extra/') and name == 'combat':
            name = 'combat.bio'
        elif file.endswith('.sve') and name in {'credits', 'artimer1', 'artimer2', 'artimer3', 'artimer4'}:
            name += '.sve'
        counts[file] += 1
        kinds[kind] += 1
        check(not re.search(r'\b(?:убедюсь|пораспро\w*|пораспра\w*|мутфрукт\w*)\b', t, re.I),
              file, i, 'проверить написание', t)
        if re.search(r'\bjet\b', en, re.I):
            check(not re.search(r'\bвинт(?:а|у|е|ом)?\b', t), file, i, 'Винт')
        # Для повтора ID в указателе достаточно первого поля. Полный контроль
        # вариантов по исходному тексту обеспечивает verify.py.
        db[name].setdefault(int(i), t)
    check(len(counts) == 1152 and sum(counts.values()) == 98077, counts.total(), len(counts))
    check(kinds == {'author': 97218, 'fixed': 254, 'extra': 605}, kinds)
    for name in ('names', 'proofreading'):
        rows = load(name)
        if name == 'names':
            check(rows and not any(r[-2] for r in rows), 'подстановки имён')
        else:
            check(len(rows) == 939 and all(r[-1] == '0' for r in rows), 'check_text')
    return db, counts


def links(db):
    result = []
    for group, name, i, fragment in table(ROOT/'ru/checks/cross_links.tsv'):
        t = db[name].get(int(i), '')
        check(normalize(fragment) in t, group, name, i, fragment, t)
        result.append([group, name, i, fragment, t])
    for a, b, i, j in [('ncrc8', 'ziradio', 106, 51), ('khansm1', 'ziradio', 102, 102),
                       ('mrndc27', 'mrndc27', 235, 300), ('editor', 'perk', 1010, 171),
                       ('pro_item', 'pro_item', 4601, 9301)]:
        check(db[a][i] == db[b][j], a, i, b, j)
    save('cross_links', ['Линия', 'Файл', 'ID', 'Фрагмент', 'Текст'], result)
    return len({r[0] for r in result}), len(result)


def latin():
    # Только заранее разобранные в журналах вхождения. Новая строка требует сверки.
    reasons = {}

    def add(name, ids, why):
        for i in ids:
            reasons[name, i] = why

    add('groomc15', [189], 'Латинская фраза персонажа')
    add('mori5', [211, 212, 213, 251, 252, 253], 'Буква поезда и маркировка модели')
    add('v22i17', [201, 222], 'Идентификатор CecilBusby на терминале')
    add('vcmainwk', [357], 'Пометка автора о сохранении следующей строки')
    add('ziwepcmp', [403], 'Та же модель оружия, что в PRO_ITEM 78000')
    add('editor', [616, 617, 618, 620], 'Имя файла или основа имени при экспорте')
    add('item', [1, 2], 'Число, знак и подстановка названия')
    add('pro_crit', [64000, 64100, 64200, 64300, 64400, 103200, 103300, 103400, 104100], 'Псевдоним')
    add('pro_item', [29600, 35300, 50000, 78000], 'Маркировка оружия')
    add('proto', [307, 309, 314], 'Калибр')
    add('scrname', [1703, 1704, 1705, 1706, 1707, 1708, 1823, 2602, 2627], 'Псевдоним')
    add('scrname', [1787, 1962], 'Заглушка исходника')
    add('scrnset', [100, 144, 147, 200], 'Название программы или графического режима')
    rows = []
    for filename, i, label, en, t in load('review'):
        reason = reasons.pop((Path(filename).stem.lower(), int(i)), None)
        check(reason and label == 'латиница', filename, i, label)
        rows.append([filename, i, en, t, reason])
    check(not reasons, 'состав отметок изменился', reasons)
    save('cross_latin', ['Файл', 'ID', 'Оригинал', 'Перевод', 'Почему оставлено'], rows)
    return len(rows)


# Последовательность проверки STAT_gender и двух прямых gsay_reply.
PAIR = re.compile(rb'\x80\xbf\xc0\x01\0\0\0\x22\x80\xca\xc0\x01\0\0\0\0\x80\x33\x80\x2f'
                  rb'\xc0\x01\0\0(..)\xc0\x01\0\0(..)\x81\x1e\xc0\x01\0\0..\x80\x04'
                  rb'\xc0\x01\0\0(..)\xc0\x01\0\0(..)\x81\x1e', re.S)
# Прямые обращения к сообщению по двум целым константам.
CALL = re.compile(rb'\xc0\x01\0\0(..)\xc0\x01\0\0(..)'
                  rb'(?:\x81\x1e|\xc0\x01\0\0(..)\xc0\x01....\x81\x21)', re.S)


def procedures(data):
    count = struct.unpack_from('>I', data, 42)[0]
    start = 46 + count * 24
    for offset, *rest in struct.iter_unpack('>6I', data[46:start]):
        name = data[start+offset:start+offset+80].partition(b'\0')[0]
        yield name.decode('latin1')


def dialogue(db):
    pairs, options, replies = {}, defaultdict(list), defaultdict(list)
    ids = {file.partition('.')[0]: i for i, file in enumerate(read_list(MOD/'scripts/scripts.lst'), 1)}
    dialog = {Path(file).stem.lower() for file in json.loads((ROOT/'ru/reviewed.json').read_text('utf8'))}
    for path in sorted((MOD/'scripts').glob('*.int')):
        f = path.stem.lower()
        if f not in dialog or f not in ids:
            continue
        data = path.read_bytes()
        procs = list(procedures(data))
        for m in PAIR.finditer(data):
            x, first, y, second = (int.from_bytes(b, 'big') for b in m.groups())
            if x == y == ids[f]:
                pairs[f, first, second] = [hex(m.start()), db[f][first], db[f][second]]
        for m in CALL.finditer(data):
            script, n, target = (int.from_bytes(g, 'big') if g else None for g in m.groups())
            if script != ids[f]:
                continue
            if target is None:
                replies[f, n].append(hex(m.start()))
            elif target < len(procs):
                options[f, n].append((hex(m.start()), procs[target]))
    save('cross_gender', ['Файл', 'ID муж.', 'ID жен.', 'Адрес', 'Герой', 'Героиня'],
         [[*key, *row] for key, row in sorted(pairs.items())])
    both = replies.keys() & options.keys()
    absent = {k for k in replies.keys() | options.keys() if k[1] not in db[k[0]]}
    check(both == {('dgc22', 2011), ('khansc10', 241), ('khansc13', 661), ('lvc13', 202),
                   ('wendc23', 891)}, 'двойные назначения', both)
    check(absent == {('lvc113', 258)} | {('lvc9', i) for i in [212, 213, 214, 215, 222,
          223, 224, 225, 304, 322]}, 'расхождения с исходными MSG', absent)
    # Здесь метки в исходном MSG и фактические переходы INT различаются.
    routes = {
        ('khansc13', 661): (['node051'], 'не хочу'),
        ('khansc13', 662): (['node079'], 'прокатиться'),
        ('khansc13', 911): (['node072'], '[Дальше]'),
        ('lvc3', 492): (['node029', 'node999'], '[Завершить обряд]'),
        ('lvc9', 211): (['node003'], '[Дальше]'),
        ('lvc9', 221): (['node007'], '[Дальше]'),
        ('lvc18', 361): (['node010'], '[Дальше]'),
        ('dgc22', 2011): (['node179'], 'Таннеру'),
        ('dgc22', 2012): (['node999'], 'Пока-пока'),
        ('dgc21', 352): (['node006', 'node999'], 'Погляжу'),
        ('ncrc4', 564): (['node065'], 'НКР-15'),
    }
    for key, (targets, fragment) in routes.items():
        f, i = key
        check(sorted({name.lower() for _, name in options[key]}) == targets and fragment in db[f][i],
              key, targets, fragment)
    rows = []
    for key in sorted(both | absent | routes.keys()):
        f, i = key
        kind = 'Нет ID в MSG' if key in absent else 'Обе роли' if key in both else 'Переход'
        rows.append([kind, f, i, ', '.join(replies.get(key, [])),
                     ', '.join(f'{at} {name}' for at, name in options.get(key, [])), db[f].get(i, '')])
    save('cross_roles', ['Причина', 'INT', 'ID', 'Реплика NPC', 'Ответ и переход', 'Текст'], rows)
    check(len(pairs) == 352 and all(m and w for _, m, w in pairs.values()), 'пары', len(pairs))
    return dict(pairs=len(pairs), pair_files=len({p[0] for p in pairs}),
                direct_replies=len(replies), direct_choices=len(options), mixed=len(both),
                missing=len(absent))


if __name__ == '__main__':
    db, counts = corpus()
    groups, fragments = links(db)
    results = dict(files=len(counts), fields=sum(counts.values()), groups=groups,
                   fragments=fragments, latin=latin(), **dialogue(db))
    (REPORTS/'cross.json').write_text(json.dumps(results, indent=2), encoding='utf8')
    print(results)
