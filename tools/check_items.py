"""Сверка инвентаря сборки с двоичными PRO без запуска игры.

Запускать после build.py. По умолчанию архивы ищутся в родительской папке MutantsRising.
Можно передать путь к каталогу с master.dat первым аргументом.
"""
import csv
from pathlib import Path
import re
import struct
import sys

from resources import FALLOUT, ROOT, MOD, TEXT, MSG, decode, read_list, read_prototypes

TYPES = ('броня', 'контейнер', 'препарат', 'оружие', 'боеприпасы', 'прочее', 'ключ')
REPORT = ROOT / 'reports/items.tsv'


def main(game):
    src = {int(i): decode(b).strip() for i, _, b in MSG.findall((TEXT/'game/pro_item.msg').read_bytes())}
    path = ROOT/'build/mr_ru/text/english/game/pro_item.msg'
    ru = {int(i): b.decode('cp1251').strip() for i, _, b in MSG.findall(path.read_bytes())}
    scripts = read_list(MOD/'scripts/scripts.lst')
    prototypes = {pid: (file, source, data) for pid, file, source, data in read_prototypes(game, 'items')}
    errors = []
    rows = []
    if {i//100 for i in ru} != set(prototypes):
        errors.append('Набор PID в PRO_ITEM не совпадает с items.lst.')
    total_strength = total_ammo = 0
    for pid, (file, source, data) in prototypes.items():
        proto_id, msg, _, _, _, _, _, sid, kind = struct.unpack_from('>9i', data)
        if (proto_id, msg) != (pid, pid*100) or not ru.get(msg):
            errors.append((pid, file, 'PID или номер названия', proto_id, msg))
            continue
        index = sid & 0xffffff
        script = scripts[index] if sid != -1 else ''
        desc = ru.get(msg+1, '')
        st = re.search(r'Мин\. СЛ (\d+)\.', desc)
        if re.search(r'\bMin\.?\s*ST\b', src.get(msg+1, ''), re.I) and not st:
            errors.append((pid, 'потеряно требование к силе'))
        strength = ammo = ammo_name = capacity = ''
        if kind == 3:
            # Смещения от начала PRO. СЛ 85, калибр 109, PID заряда 113, ёмкость 117.
            strength, caliber, charge, capacity = struct.unpack_from('>i20xiii', data, 85)
            if charge != -1:
                ammo = charge
                ammo_name = ru.get(ammo*100, '')
                total_ammo += 1
                if (ammo not in prototypes or not ammo_name or capacity <= 0 or
                        struct.unpack_from('>i21xi', prototypes[ammo][2], 32) != (4, caliber)):
                    errors.append((pid, 'боеприпасы', ammo, caliber, capacity))
        if st:
            total_strength += 1
            if int(st[1]) != strength:
                errors.append((pid, 'СЛ в тексте и прототипе', st[1], strength))
        rows.append([pid, file, source, TYPES[kind], msg, src[msg], ru[msg], desc,
                     strength, ammo, ammo_name, capacity, index+101 if script else '', script])
    with REPORT.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(['PID', 'Файл', 'Источник PRO', 'Тип', 'ID названия', 'Оригинал', 'В сборке',
                         'Описание в сборке', 'Мин. СЛ по PRO', 'PID заряда', 'Штатный заряд',
                         'Ёмкость по PRO', 'ID SCRNAME', 'Скрипт прототипа'])
        writer.writerows(rows)
    for problem in errors:
        print(problem)
    print(f'Предметов {len(rows)}, требований к силе {total_strength}, связей с боеприпасами '
          f'{total_ammo}. Замечаний {len(errors)}.')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else FALLOUT))
