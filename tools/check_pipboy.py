"""Связи журнала, голодисков и карт Mutants Rising. Запускать после build.py."""
import csv
from collections import defaultdict
from itertools import combinations
import json
import re

from resources import ROOT, MOD, MSG, paragraphs

GAME = ROOT / 'build/mr_ru/text/english/game'
REPORTS = ROOT / 'reports'
WIDTHS = json.loads((ROOT / 'ru/font101.json').read_text('utf8'))


def require(ok, *message):
    if not ok:
        raise ValueError(message)


def width(text):
    return sum(WIDTHS[b] for b in text.encode('cp1251'))


def read_msg(name):
    fields = MSG.findall((GAME / (name + '.msg')).read_bytes())
    return {int(i): t.decode('cp1251') for i, _, t in fields}


def records(file):
    for line in (MOD / 'data' / file).read_text('latin1').splitlines():
        content = line.partition('#')[0].strip()
        if content:
            yield tuple(map(int, content.split(',')))


def sections(file, prefix):
    # В этих INI встречаются повторные ключи и комментарии в конце строки.
    active = None
    pattern = re.compile(r'\[' + prefix + r'\s+(\d+)\]', re.I)
    for line in (MOD / 'data' / file).read_text('latin1').splitlines():
        line = line.partition(';')[0].strip()
        if line.startswith('['):
            match = pattern.fullmatch(line)
            active = int(match[1]) if match else None
        elif active is not None and '=' in line:
            key, value = line.split('=', 1)
            yield active, key.strip().lower(), value.strip()


def report(name, header, rows):
    with (REPORTS / (name + '.tsv')).open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(header)
        writer.writerows(rows)


def quest_lines(text):
    # Оценка для двузначного номера задания в пределах одного города.
    line = '99.'
    lines = 1
    for word in text.split():
        require(width(word) <= 350, 'Слово не помещается', word)
        if width(line + ' ' + word) <= 350:
            line += ' ' + word
        else:
            lines += 1
            line = word
    return lines


def quests(pip, places):
    text = {i: s for i, s in read_msg('quests').items() if s.strip()}
    links = {}
    for location, i, var, start, end in records('quests.txt'):
        require(i in text and i not in links, 'QUESTS', i)
        label = places[location]
        require(label.strip() and width(label) <= 175, 'Название места', location)
        require(width(label + ' ' + pip[210]) <= 342, 'Заголовок журнала', location)
        links[i] = location, label, var, start, end
    rows = [(i, s, *links.get(i, ('',)*5), quest_lines(s)) for i, s in sorted(text.items())]
    require(len(rows) == 179 and len(links) == 156, 'Изменился состав журнала')
    require(text[3505] == '.', 'Заглушка 3505')
    items = read_msg('pro_item')
    for i, pid in ((806, 938), (814, 937)):
        require(items[pid*100].strip().lower() in text[i].lower(), 'Ментаты для Беркена', i, pid)
    for row in rows:
        require(row[-1] <= 2, 'Проверить переносы задания', row[0], row[1])
    report('quests', ['QUESTS', 'Задание', 'MAP', 'Место', 'GVAR', 'Показ', 'Завершение',
                      'Оценка строк с номером'], rows)
    print(f'Журнал. Записей {len(rows)}, привязок {len(links)}, '
          f'без привязки {len(rows)-len(links)}, до {max(r[-1] for r in rows)} строк с номером.')


def holodisks(pip):
    visible = {i for group in paragraphs() for i, _ in group}
    listed = set()
    rows = []
    for var, name, first in records('holodisk.txt'):
        # В правом столбце CE сдвигает начало вывода на 175 + 8 пикселей.
        label = pip[name]
        require(label.strip() and width(label) <= 350-175-8, 'Заголовок', name, label, width(label))
        ids = []
        for i in range(first, first+500):
            require(i in pip and i not in listed, 'Неверный ID голодиска', name, i)
            listed.add(i)
            if pip[i] == '**END-DISK**':
                break
            if i in visible:
                ids.append(i)
            else:
                require(not pip[i].strip() or pip[i] == '**END-PAR**', 'Разделитель', i)
        else:
            raise ValueError(('Нет конца голодиска', name))
        longest = max(ids, key=lambda n: width(pip[n]))
        require(width(pip[longest]) <= 350, 'Строка голодиска', longest)
        rows.append((name, label, width(label), var, first, i, len(ids), longest, width(pip[longest])))
    require(len(rows) == 21 and visible <= listed, 'Изменился состав голодисков')
    require({n for n in range(10000, 10025) if pip[n] != pip[n+7000]} <= set(range(10015, 10019))
            and 'мальчишке' in pip[10015] and 'девчонке' in pip[17015], 'Варианты письма Кэссиди')
    report('holodisks', ['Заголовок ID', 'Название', 'Ширина названия', 'GVAR', 'Начало',
                          'Конец', 'Строк текста', 'Самая широкая строка', 'Ширина строки'], rows)
    print(f'Голодиски. Блоков {len(rows)}, строк {len(visible)}, '
          f'заголовки до {max(r[2] for r in rows)} из 167 пкс, текст до {max(r[-1] for r in rows)} из 350 пкс.')


def maps(world):
    art = {}
    towns = defaultdict(list)
    rows = []
    for area, key, value in sections('city.txt', 'Area'):
        if key == 'townmap_art_idx':
            art[area] = int(value)
        if not key.startswith('entrance_'):
            continue
        state, raw_x, raw_y, target, *_ = value.split(',')
        x, y = int(raw_x), int(raw_y)
        if min(x, y) < 0 or art[area] < 0:
            continue
        i = 200 + area*10 + int(key.split('_')[1])
        label = world[i]
        require(label.strip(), 'Пустая подпись входа', i)
        towns[area].append((i, x, y, width(label)))
        rows.append((area, art[area], i, label, x, y, width(label), state, target.strip()))
    require(len(towns) == 13 and len(rows) == 42, 'Изменился набор переходов', len(towns), len(rows))
    gaps = []
    for entries in towns.values():
        for (i, x, y, w), (j, xx, yy, ww) in combinations(entries, 2):
            if abs(y-yy) < 12:
                gaps.append((abs(x-xx) - (w+ww)/2, i, j))
    gap, left, right = min(gaps)
    require(gap > 0, 'Перекрытие подписей', left, right)
    report('townmaps', ['Зона', 'FRM', 'WORLDMAP', 'Подпись', 'X', 'Y', 'Ширина',
                        'Начальное состояние', 'Переход'], rows)
    # Таблица 0 (DstN) унаследована от Fallout 2. В моде её имя не задано ни одной клетке.
    encounters = set()
    for table, key, _ in sections('worldmap.txt', 'Encounter Table'):
        if table and re.fullmatch(r'enc_\d+', key):
            i = 3000 + table*50 + int(key[4:])
            require(i not in encounters and world.get(i, '').strip(), 'Встреча', i)
            encounters.add(i)
    require(len(encounters) == 510 and encounters == {n for n, s in world.items() if n > 3000 and s.strip()},
            'Изменились привязки встреч', len(encounters))
    print(f'Карты. Схем {len(towns)}, подписей {len(rows)}, минимальный зазор {gap:g} пкс '
          f'({left}, {right}), встреч {len(encounters)}.')


if __name__ == '__main__':
    pip = read_msg('pipboy')
    quests(pip, read_msg('map'))
    holodisks(pip)
    maps(read_msg('worldmap'))
