"""Проверка игровых строк по правилам вывода Fallout 2 CE. См. ИНТЕРФЕЙС.md."""
from collections import Counter
from configparser import ConfigParser
import csv
import json
from pathlib import Path
import re
import struct
import sys

from resources import MR, FALLOUT, ROOT, MSG, read_prototypes

OUT = ROOT / 'build/mr_ru/text/english/game'
REPORTS = ROOT / 'reports'
COUNTS = dict(combat=892, custom=41, dbox=4, editor=285, intrface=8, inventry=34,
              item=20, lsgame=42, misc=126, options=57, perk=238, proto=244,
              script=3, skill=96, skilldex=10, stat=97, trait=32, ce=2, scrnset=87)
FONTS = {n: json.loads((ROOT/f'ru/font{n}.json').read_text('utf8')) for n in range(101,105)}
TOKENS = re.compile(r'%[ds%]|\\n')
TARGETS = {
    50:'Рейдер', 51:'Бандитка', 52:'Ребенок', 53:'Супермутант', 54:'Гуль',
    55:'Брамин', 56:'Радскорпион', 57:'Кротокрыс', 58:'Летун', 59:'Кентавр',
    60:'Робот', 61:'Пес', 62:'Богомол', 63:'Коготь смерти', 64:'Хищное растение',
    65:'Вы', 67:'Геккон', 68:'Пришелец', 69:'Гигантский муравей',
    70:'Гигантский муравей', 71:'Телохранитель',
}


def fields(k):
    return [(int(i), s.decode('cp1251')) for i, _, s in MSG.findall((OUT/(k+'.msg')).read_bytes())
            if s.strip()]


def require(ok, *info):
    if not ok:
        raise ValueError(info)


def width(text, font=101):
    return sum(FONTS[font][c] for c in text.encode('cp1251'))


def bounds(k, i):
    if k == 'combat' and 1000 <= i < 5000 and i % 10 < 8:
        return 101, 93
    if k == 'skilldex' and i >= 102:
        return 103, 86
    if k == 'custom' and i >= 100:
        return 101, 248
    if k == 'intrface':
        return 101, 130
    if k == 'inventry':
        if 7 <= i <= 13:
            return 101, 64
        if i in (21, 23):
            return 103, 200
    if k == 'editor':
        if 200 <= i <= 209:
            return 101, 65
        if i == 300:
            return 101, 69
        if 301 <= i <= 311:
            return 101, 94
        if 312 <= i <= 318:
            return 101, 128
        if (1000 <= i <= 1036 and i != 1012) or 3000 <= i <= 3008:
            return 102, 265
    if 100 <= i < {'perk':220, 'skill':118, 'stat':138, 'trait':116}.get(k, 0):
        return 102, 265
    return None


def write_report(name, header, rows):
    with (REPORTS/f'{name}.tsv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(header)
        writer.writerows(rows)


def check_fields():
    with (REPORTS/'bilingual.tsv').open(encoding='utf-8-sig') as f:
        entries = csv.reader(f, delimiter='\t')
        next(entries)
        grouped = {k: [] for k in COUNTS}
        for path, i, mode, src, dest in entries:
            k = Path(path).stem.lower()
            if path.startswith('game/') and k in grouped:
                grouped[k].append((int(i), mode, src, dest))
    rows = []
    data = {}
    for k, count in COUNTS.items():
        raw = fields(k)
        require(len(raw) == count, k, len(raw))
        data[k] = dict(raw)
        for (i, s), (j, mode, src, dest) in zip(raw, grouped[k], strict=True):
            require(i == j and s.strip() == dest and TOKENS.findall(src) == TOKENS.findall(s), k, i, s)
            require(mode == ('fixed' if (k, i) == ('editor', 1012) else 'author'), k, i, mode)
            if k == 'skill' and 300 <= i <= 317:
                stats = dict(zip('ST PE EN CH IN AG LK'.split(), 'СЛ ВО ВЫ ПР ИН ЛО УД'.split()))
                formula = re.sub('[A-Z]{2}', lambda m: stats[m[0]], src)
                require(formula.replace(' ', '') == s.replace(' ', ''), 'формула', i, src, s)
            area = bounds(k, i)
            w = width(s, area[0]) if area else ''
            if area:
                require(w <= area[1], k, i, w, area[1], s)
            rows.append([k, i, src, s, len(s), ' '.join(TOKENS.findall(s)),
                         area[0] if area else '', w, area[1] if area else ''])
    write_report('interface', ['MSG','ID','Оригинал','В сборке','Байт','Подстановки',
                               'Шрифт','Ширина','Предел'], rows)
    print(f'Интерфейс: {len(data)} таблиц, {len(rows)} сообщений, '
          f'{sum(bool(r[-1]) for r in rows)} проверок ширины.')
    return data


def sample(rows, group, refs, text, limit=1024):
    text = text.strip()
    require(len(text.encode('cp1251')) < limit and not TOKENS.search(text), group, refs, text)
    require(not re.search(r' {2}| [,.!;?]|\.(?!\.)[А-Яа-я+]|\.\.$|[?!]\.$', text), group, refs, text)
    require(text.count('(') == text.count(')'), group, refs, text)
    rows.append([group, refs, text, len(text)])


def check_combat(c):
    rows = []
    loc = {i:s for i,s in c.items() if 1000 <= i < 5000}
    require(Counter(i % 10 for i in loc) == Counter({n:46 for n in range(9)}), 'части тела')
    require(all(i - i % 10 + n in loc for i in loc for n in range(9)), 'неполная группа целей')
    require(c[108] == ' и ' and c[506] == c[556] == 'Вы', 'союз, местоимения')
    for base, flags, name in [(500,200,c[506]), (550,250,c[556]), (600,300,'Бакстер'), (700,400,'Джейн')]:
        for i in range(base, base+35):
            if i not in c or i == base+6:
                continue
            args = [name, 'Рейдер' if i == base+9 else c[1110]]
            line = c[i] % tuple(args.pop(0) if t == '%s' else 17 for t in TOKENS.findall(c[i]))
            sample(rows, 'Шаблон', i, line if i in (base+8, base+9) else line+'.', 280)
        for n in range(23):
            if n in (8,9):  # DAM_HIT и DAM_CRITICAL движок не перечисляет.
                continue
            i = base + (14 if 12 <= n <= 21 else 13)
            line = c[i] % (name if i == base+14 else (name, 17))
            sample(rows, 'Исход', f'{i} + {flags+n}', line + c[108] + c[flags+n] + '.', 280)
        sample(rows, 'Смерть', flags+7, name + ' ' + c[flags+7] + '.', 280)
        sample(rows, 'Два последствия', flags, c[base+23] % name + ', ' + c[flags+1]
               + c[108] + c[flags+2] + '.', 280)
    for i, part in loc.items():
        sample(rows, 'Прицел', i, c[512] % ('Вы', part, 12) + '.', 280)
    for i, s in c.items():
        if i < 5000:
            continue
        require(s.startswith('. ') and not s.endswith(('.', '!', '?', ' ')), i, s)
        who = TARGETS[i//100]
        base = {51:720, 65:520}.get(i//100, 620)
        sample(rows, 'Критический удар', i, c[base] % (who, 21) + s + '.', 280)
    require(sum(i >= 5000 for i in c) == 305, 'критические попадания')
    write_report('combat_log', ['Ситуация','ID COMBAT','Пример вывода','Байт'], rows)
    print(f'Журнал боя: {len(rows)} примеров, максимум {max(r[3] for r in rows)} байт.')


def check_effects(data):
    # В русской Fallout 2 для 1107 и 1108 оставалось +2. В моде эффекты изменены.
    cfg = ConfigParser(interpolation=None)
    cfg.read(MR/'Perks.ini', encoding='cp1252')
    for section, stat in [(6,13), (7,14), (13,12), (100,12)]:
        effect = cfg[str(section)]
        line = data['perk'][1101+section]
        require(effect.getint('Stat') == stat and re.findall(r'\d+', line) == [effect['StatMag']],
                'Perks.ini', section, line)
    require(cfg['t11']['StatMod'] == '4|-1|24|10|25|10|26|10|27|10|28|10|29|10|30|10'
            and re.findall(r'[+-]?\d+', data['trait'][211]) == ['-1','+10'], 'TRAIT 211')
    require(cfg['t12']['StatMod'] == '1|1' and cfg['t12']['SkillMod'] == '14|-10|15|-10|17|40'
            and re.findall(r'[+-]?\d+', data['trait'][212]) == ['+1','+40','10'], 'TRAIT 212')


def check_examples(data):
    rows = []
    p, e, sk, st, m = [data[k] for k in ('proto','editor','skill','stat','misc')]
    items = dict(fields('pro_item'))
    # Осмотр с «Наблюдательностью» и без неё. Формат для оружия собирается до подстановки.
    for i in range(500,505):
        for j in (518,520,522,523,524):
            for end in ([532,533] if j == 518 else [None] if j == 520 else [None,530,531]):
                sample(rows, 'PROTO', f'{j} / {i} / {end or "-"}', p[j] % p[i] + (p[end] if end else ''))
    for i in (535,536,537):
        for j in (544,545,546,547):
            fmt = p[i]+p[j]
            require(len(fmt) < 80, i, j, fmt)
            args = (23,40) + {546:(items[600],), 547:(items[800],8,12,items[3000])}.get(j, ())
            for end in ([530,531] if j == 544 else [None] if j == 545 else [None,530,531]):
                sample(rows, 'PROTO', f'{i} / {j} / {end or "-"}', fmt % args + (p[end] if end else ''))
    for i in range(622,627):
        require(p[i].endswith('. '), i, p[i])
        sample(rows, 'PROTO', f'621 / {i}', p[621] % (p[i],325))
    for j in (520,521,525,526):
        for i in range(530,535):
            sample(rows, 'SKILL', f'{j} / {i}', sk[j] % sk[i])
    for i in (1,2):
        for j in range(100,138):
            sample(rows, 'ITEM + STAT', f'{i} / {j}', data['item'][i] % (2,st[j]))
    for i in (5000,5001,5002):
        sample(rows, 'MISC', i, 'Бакстер ' + m[i] + ' ' + items[4000 if i == 5000 else 800] + '.')
    for i in range(1450,1470):
        line = p[i] + ' ' + e[126]
        require(width(line,102) <= 265, i, line)
        sample(rows, 'PROTO + EDITOR', f'{i} / 126', line)
    for i in (607,608):
        sample(rows, 'EDITOR', i, 'PLAYER.GCD'+e[i])
    for i in (118,140,142,148,157,160,605,5000,5002,5004):
        sample(rows, 'EDITOR', i, e[i]+' '+e[i+1])
    require([e[i] for i in range(200,210)] == [st[i] for i in range(301,311)], 'оценки характеристик')
    require([data['inventry'][i] for i in range(7)] == 'СЛ ВО ВЫ ПР ИН ЛО УД'.split(), 'SPECIAL')
    for i,j in [(1004,154),(1005,155),(1006,156),(1007,157),(1008,158),(1010,171),(1011,172)]:
        require(e[i] == data['perk'][j], i, j, 'зависимости')
    sheets = [s for i,s in fields('editor') if i == 0]
    require(len(sheets) == 9, 'макеты')
    for n, s in enumerate(sheets[:7]):
        require([i+1 for i,c in enumerate(s) if c == ':'] == ([20,42,67] if n < 4 else [20,42]), s)
    for n, ids in enumerate([(624,625,626),(627,628,629),(630,631,632),(633,634,635),
                             (636,637),(638,639),(640,641)]):
        sizes = ['00', ('000/000','000','00','00','000%','000%','000%')[n], '00']
        line = ' '.join(e[i]+' '+sizes[j] for j,i in enumerate(ids))
        require([i+1 for i,c in enumerate(line) if c == ':'] == ([20,42,67] if n < 4 else [20,42]), line)
    write_report('interface_examples', ['Таблицы','ID','Пример вывода','Байт'], rows)
    print(f'Осмотр, навыки и другие сообщения: {len(rows)} примеров.')


def check_ammo(game, inv, proto):
    rows = []
    names = dict(fields('pro_item'))
    weapons = max_damage = 0
    for pid, _, _, b in read_prototypes(game, 'items'):
        if struct.unpack_from('>i',b,32)[0] != 3:
            continue
        weapons += 1
        lo, hi, _, r1, r2 = struct.unpack_from('>5i',b,61)
        radius = max(r1,r2)
        damage = f'{inv[15]} {lo}-{hi}' + (f'   {inv[16]} {radius}' if radius > 1 else '')
        max_damage = max(max_damage, width(damage))
        require(width(damage) <= 140, pid, damage)
        charge, capacity = struct.unpack_from('>ii',b,113)
        if charge == -1:
            continue
        ammo = names[charge*100]
        counter = f'{inv[17]} {capacity}/{capacity}'
        line = counter + ' ' + ammo
        require(width(counter) <= 140, pid, counter)
        rows.append([pid,names[pid*100],charge,ammo,line,width(line),int(width(line)>140),
                     proto[526] % (capacity,capacity,ammo)])
    write_report('interface_ammo', ['PID','Оружие','PID заряда','Боеприпасы','Инвентарь',
                                    'Ширина','Длиннее 140','Осмотр'], rows)
    print(f'Оружие: {weapons}, базовый урон и дальность до {max_damage} пикс. '
          f'Длинных названий после счетчика: {sum(r[6] for r in rows)} из {len(rows)} '
          f'({len({r[2] for r in rows if r[6]})} видов боеприпасов).')


if __name__ == '__main__':
    data = check_fields()
    check_effects(data)
    check_combat(data['combat'])
    check_examples(data)
    check_ammo(Path(sys.argv[1]) if len(sys.argv)>1 else FALLOUT,
               data['inventry'], data['proto'])
