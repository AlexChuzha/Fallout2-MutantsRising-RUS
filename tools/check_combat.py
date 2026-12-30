"""Проверка двух таблиц боевых реплик после сборки. Игру не запускает.

Запускать с путём к каталогу Fallout 2 или оставить путь по умолчанию.
В отчёте показаны исходные назначения PRO. Скрипты и карты могут их менять.
"""
from collections import Counter, defaultdict
from configparser import ConfigParser
import csv
import json
from pathlib import Path
import struct
import sys

from resources import FALLOUT, ROOT, MOD, TEXT, MSG, decode, read_prototypes

BUILD = ROOT/'build/mr_ru/text/english'
WIDTH = json.loads((ROOT/'ru/font101.json').read_text('utf8'))
EVENTS = {
    'run': 'Отступление', 'move': 'Сближение', 'attack': 'Атака', 'miss': 'Промах',
    'hit_head': 'Голова', 'hit_left_arm': 'Левая рука', 'hit_right_arm': 'Правая рука',
    'hit_torso': 'Туловище', 'hit_right_leg': 'Правая нога', 'hit_left_leg': 'Левая нога',
    'hit_eyes': 'Глаза', 'hit_groin': 'Пах',
}


def require(ok, *info):
    if not ok:
        raise ValueError(info)


def report(name, header, rows):
    with (ROOT/'reports'/f'{name}.tsv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(header)
        writer.writerows(rows)


def labels(name):
    return {int(i): s.decode('cp1251').strip() for i, _, s in MSG.findall((BUILD/name).read_bytes())}


def estimate(body):
    # Оценка по целым словам. Шрифт 101, ширина области плавающего текста 200.
    lines = 1
    used = 0
    for word in body.split():
        length = sum(WIDTH[x] for x in word)
        require(length <= 200, 'Длинное слово', word.decode('cp1251'))
        if used and used + WIDTH[32] + length > 200:
            lines += 1
            used = 0
        used += (WIDTH[32] if used else 0) + length
    return lines


def packets(game):
    ai = ConfigParser(interpolation=None)
    ai.read(MOD/'data/ai.txt', encoding='latin1')
    packets = {ai[n].getint('packet_num'): n for n in ai.sections()}
    require(len(packets) == len(ai.sections()) == 191, 'Пакеты AI.TXT')
    ranges = defaultdict(list)
    for num, name in sorted(packets.items()):
        section = ai[name]
        require(section.getint('font') == 101, 'Сменился шрифт', name)
        for event in EVENTS:
            lo, hi = (int(section[event+'_'+suffix]) for suffix in ('start', 'end'))
            require(lo <= hi, name, event)
            ranges[event, lo, hi].append(num)
    names = labels('game/pro_crit.msg')
    rows = []
    for pos, file, source, data in read_prototypes(game, 'critters'):
        pid, msg = struct.unpack_from('>2i', data)
        num = struct.unpack_from('>i', data, 36)[0]
        require(num in packets and pid >> 24 == 1, 'Неверный прототип', pos, pid, num)
        section = ai[packets[num]]
        # У позиций 499–503 внутренний PID и имя взяты из других позиций.
        rows.append((pos, file, source, pid & 0xFFFFFF, msg, names.get(msg, ''), num,
                     packets[num], section['chance'], section['hit_head_start'],
                     section['run_start'], section['move_start'], section['attack_start'],
                     section['miss_start']))
    require(len(rows) == 1041, 'Состав critters.lst')
    report('combat_actors', ['Позиция', 'PRO', 'Источник', 'Внутренний PID', 'ID PRO_CRIT',
                             'Имя по PRO', 'Пакет', 'Секция AI.TXT', 'chance', 'Голова от',
                             'Бегство от', 'Движение от', 'Атака от', 'Промах от'], rows)
    return ranges


def event_report(ranges, fields):
    rows = []
    mapped = set()
    for (event, lo, hi), nums in sorted(ranges.items(), key=lambda item: item[0][1:]):
        ids = range(lo, hi+1)
        mapped.update(ids)
        missing = [i for i in ids if i not in fields]
        blank = [i for i in ids if i in fields and not fields[i].strip()]
        rows.append((event, EVENTS[event], lo, hi, ', '.join(map(str, nums)),
                     len(ids)-len(blank)-len(missing), ', '.join(map(str, blank)),
                     ', '.join(map(str, missing))))
    report('combat_ranges', ['Событие', 'Контекст', 'От', 'До', 'Номера пакетов',
                             'С текстом', 'Пустые поля', 'Нет в COMBATAI'], rows)
    print(f'AI.TXT. Диапазонов {len(rows)}, уникальных ID {len(mapped)}, '
          f'отсутствуют {len(mapped-fields.keys())}, '
          f'пусты {sum(i in fields and not fields[i].strip() for i in mapped)}.')


def messages(name, size, repeats):
    src = TEXT/'game'/(name+'.msg')
    bak = {(int(i), s.strip()) for i, _, s in MSG.findall(src.with_suffix('.bak').read_bytes())}
    original = MSG.findall(src.read_bytes())
    built = MSG.findall((BUILD/'game'/src.name).read_bytes())
    seen = defaultdict(list)
    fields = {}
    rows = []
    for (i, voice, en), (j, audio, body) in zip(original, built, strict=True):
        require((i, voice) == (j, audio), name, i, j)
        n = int(i)
        ru = body.decode('cp1251').strip()
        fields[n] = ru
        if not en.strip():
            require(body == en, name, n, 'Заполнена пустая строка')
            continue
        require(ru and len(body) < 260, name, n, 'Размер буфера боевой реплики')
        key = n, decode(en.strip())
        seen[n].append(ru)
        rows.append((src.name, n, len(seen[n]), key[1], ru, len(body), estimate(body),
                     'да' if (n, en.strip()) in bak else 'нет'))
    require(len(rows) == size and len(rows)-len(seen) == repeats, name, 'Изменилось число строк')
    for n, texts in seen.items():
        require(len(set(texts)) == len(texts), name, n, 'Потерян вариант', texts)
    print(f'{src.name}. Строк {len(rows)}, повторных ID {repeats}, '
          f'максимум {max(r[5] for r in rows)} байт, до {max(r[6] for r in rows)} строк по расчёту.')
    return fields, rows


def main(game):
    primary, a = messages('combatai', 3631, 10)
    other, b = messages('cmbatai2', 1837, 8)
    pairs = {(r[1], r[3]): r[4] for r in a}
    same = 0
    for _, n, _, en, ru, *_ in b:
        if (n, en) in pairs:
            require(ru == pairs[n, en], 'Расхождение общих строк', n, en, ru)
            same += 1
    require(same == 1582, 'Изменился состав общих строк')
    for offset in range(100):
        if primary.get(32800+offset):
            require(primary[32800+offset] == primary[33000+offset], 'Маллен и норманы', offset)
    guard = labels('dialog/wendc25.msg')
    for i, j in ((32802, 211), (32803, 212)):
        require(primary[i] == guard[j], 'Реплика нормана', i)
    doctor = labels('dialog/lvc12.msg')
    for i, j in ((71007, 152), (71086, 153), (71014, 154), (71022, 154),
                 (71064, 155), (71073, 155), (71046, 156)):
        require(primary[i] == doctor[j], 'Реплика врача', i)
    require('Майрон' not in ' '.join(s for i, s in primary.items() if 42000 <= i < 42200),
            'Проверить общие реплики Камдена и Майрона')
    require('Священный кактус' in primary[32701] and 'Звездный Отец' in other[32701],
            'Смешение норманов и хабологов')
    event_report(packets(game), primary)
    report('combat', ['Файл', 'ID', 'Вхождение', 'Оригинал', 'Перевод', 'Байт CP1251',
                      'Оценка строк', 'Тот же ID и текст в BAK'], a+b)
    print(f'Совпадений по ID и оригиналу {same}, остальных во второй таблице {len(b)-same}.')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else FALLOUT)
