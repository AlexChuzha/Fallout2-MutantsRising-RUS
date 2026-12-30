"""Проверки вычитанных русских текстов после build.py. Не заменяют чтение диалогов."""
import csv
import json
import re
import sys

from resources import MR, ROOT, MOD, TEXT, MSG, dat, decode, keyed, normalize, paragraphs

OUT = ROOT / 'build/mr_ru/text/english'
REPORT = ROOT / 'reports/proofreading.tsv'
ACTIONS = {'[leave]': '[Уйти]', '[more]': '[Дальше]', '[continue]': '[Дальше]',
           '[end]': '[Конец]', '[wait]': '[Подождать]', '[attack]': '[Напасть]'}
# NCRC9.INT вставляет число между открывающим полем и отдельной скобкой.
SNAKE_PRICES = {
    2490: {241: 15, 242: 5, 243: 8, 245: 3, 248: 10},
    577: {572: 30, 573: 60, 574: 180},
}
# Для каждой подстановки внизу проверяется полная фраза с пробелами из MSG.
GROOM_AMOUNTS = {
    'groomc3': [(i, end, price) for end in (323, 375, 383)
                for i, price in ((end-2, 5), (end-1, 10))],
    'groomc9': [(i, i+1, 100) for i in (231, 276, 364, 375, 592)],
}
CHECKS = [
    ('служебная пометка', r'\(missing node\)|\(нет продолжения\)|\b(?:TODO|FIXME)\b'),
    ('смешение алфавитов', r'[а-я][a-z]|[a-z][а-я]'),
    ('повтор слова', r'\b([а-я]+)\s+\1\b'),
    ('пробелы', r' {2}|\t|\[ | \]|[а-я0-9] [,.?!]'),
    ('пунктуация', r',,|\.{4}|(?<![?!.])\.\.(?!\.)|\.{2}[?!]|[?!]\.{3}|""'),
    ('редакторские варианты рода', r'\w\((?:а|ая|ый|ла|ся|ась|ася)\)'),
]
CHECKS = [(what, re.compile(pattern, re.I)) for what, pattern in CHECKS]


def problems(name, i, src, ru):
    s = ru.strip()
    if not s:
        yield 'нет текста'
        return
    for what, pattern in CHECKS:
        # У Бейли и Ардина Шэнкса и в меню оружия точка относится к калибру.
        sample = s
        if what == 'пробелы' and (name == 'v22c14' or
                                  (name == 'ziwepcmp' and i in (355, 381, 397))):
            sample = re.sub(r'(?<=калибра )\.(?=223\b|45\b)', '', s)
        if what == 'пробелы' and (name, i) == ('cedc29', 440):
            sample = re.sub(r'(?<=патрон )\.(?=223\b)', '', s)
        if what == 'пробелы' and name == 'editor' and i in (0, 653):
            # В макетах печатного личного дела пробелы выравнивают колонки.
            sample = re.sub(' +', ' ', s)
        if what == 'пробелы' and name == 'pro_item':
            # В обозначениях дюймовых калибров точка заменяет десятичную запятую.
            sample = re.sub(r'(?<= )\.(?=(?:44|45|223|308)\b)', '', s)
        # На экране диагностики лифта точки изображают ход поиска и перезагрузки.
        # Только для этих четырёх кадров и только при совпадении с оригиналом.
        if what == 'пунктуация' and name == 'cedi14' and i in (135, 140, 170, 210):
            length = 17 if i == 140 else 9
            if all(len(t) - len(t.rstrip('.')) == length for t in (src, s)):
                sample = s[:-length] + '...'
        if pattern.search(sample):
            yield what
    if src.lower() in ACTIONS and s != ACTIONS[src.lower()]:
        yield 'подпись действия'
    # У Луиджи имя заключено в кавычки на стыке полей 930 и 931.
    # Собранную фразу с именем дополнительно проверяет check_names.py.
    marks = s
    if (name, i) in [('shfc1', 930), ('ncstulit', 432)] and s.endswith('"'):
        marks = s[:-1]
    if (name, i) in [('shfc1', 931), ('ncstulit', 1432)] and s.startswith('"'):
        marks = s[1:]
    if any(marks.count(c) % 2 for c in '"*~'):
        yield 'кавычки или выделение'
    # В этих надписях между полями стоит сумма или название предмета.
    # Проверка собранной фразы находится в check_common.
    if (name, i, s) in {('zidcegrl', 327, '[У вас'), ('zidcegrl', 2327, '.]'),
                        ('zimrvend', 154, '[Получено:'), ('zimrvend', 155, ']')}:
        return
    if name == 'vltc2':
        # Меню передачи предметов состоит из нескольких полей и текста из INT.
        if i in (2094, 3004, 4004) and s == ']':
            return
        if 7161 <= i <= 7164 and ru == '[Отдать ' + ('1', '2', '3', 'все')[i-7161] + ' ':
            return
    if name == 'dgc9':
        # [Заплатить 20 крышек] или [Заплатить 50 крышек].
        # Строку с фактическими пробелами и числом проверяем в main.
        if i == 451 and s.endswith('[Заплатить'):
            s += ' 20 крышек]'
        if i == 452 and s == 'крышек]':
            s = '[Заплатить 20 ' + s
    if name == 'ncrc9':
        if i in SNAKE_PRICES and s == ']':
            return
        if any(i in prices for prices in SNAKE_PRICES.values()) and s.endswith('[$'):
            s += '0]'
    # У Вурлицера и Генри скрипт собирает действие из трех частей.
    # В check_vegas ниже проверяются границы и результат подстановки.
    if name == 'lvc12':
        if i == 311 and s.endswith('[Заплатить $'):
            s += '3000]'
        if i == 312 and s == ']':
            return
    if name == 'lvc113':
        if i in (282, 292) and s.endswith('[Отдать оружие -'):
            s += ' пистолет]'
        if i in (283, 293) and s == ']':
            return
    # В KHANSI18 начало осмотра планшета общее для двух вариантов.
    # Обе собранные ремарки и их внешние границы проверяет check_khans.
    if name == 'khansi18':
        if i == 206 and s.startswith('['):
            s += ']'
        if i in (207, 208) and s.endswith(']'):
            s = '[' + s
    if name in GROOM_AMOUNTS:
        for start, end, value in GROOM_AMOUNTS[name]:
            if i == start and s.endswith(('[Отдать', '[Отдать ей', '[Подвинуть ей по стойке')):
                s += f' {value} крышек]'
            if i == end and s.startswith('крышек]'):
                s = f'[Отдать {value} ' + s
                break
    if name == 'groomc55':
        if i == 110 and s.startswith('['):
            s += ']'
        if i == 111 and s.endswith(']'):
            s = '[' + s
    # Помехи CMRF содержат непарную скобку. Пропускаем только исходную
    # последовательность, остальную часть сообщения проверяем как обычно.
    if name == 'mori1' and i in (223, 538):
        noise = 'K<!)V@%^R&#$> '
        if not (src.startswith(noise) and s.startswith(noise)):
            yield 'искажённый позывной CMRF'
        s = s.removeprefix(noise)
    stack = []
    for ch in s:
        if ch in '[(':
            stack.append(ch)
        if ch in '])' and (not stack or stack.pop() != {']': '[', ')': '('}[ch]):
            yield 'закрывающая скобка'
            return
    if stack:
        yield 'открывающая скобка'


def fields(path):
    return {int(i): text.decode('cp1251') for i, _, text in MSG.findall(path.read_bytes())}


def check_wendover(sections, game, errors):
    """Контроль стыков в готовом CP1251. Числа для примеров, не цены из игры."""
    for parts in [
        [('wendc3', 104), ('wendc7', 103), ('wendc8', 105)],
        [('wendc3', 107), ('wendc7', 107), ('wendc8', 108), ('wendc22', 103)],
        [('wendi15', 100), ('wendi16', 100), ('wendi22', 106)],
    ]:
        if len({sections[n][i] for n, i in parts}) != 1:
            errors.append(('Уэндовер', parts, 'разные сообщения об одном событии'))
    for word, parts in [
        ('Жюстин', [('pro_item', 63801), ('scrname', 1571), ('wendc9', 101)]),
        ('Венек', [('scrname', 1963), ('pro_crit', 68600), ('quests', 314)]),
        ('Турске', [('pro_scen', 256501), ('pro_scen', 256601), ('scrname', 1559),
                    ('pro_crit', 58900), ('quests', 320), ('wendc5', 101)]),
        ('Я не хочу поджечь весь мир', [('pro_item', 62901), ('wendc28', 1211)]),
        ('Босуэлл', [('pro_crit', 78600), ('quests', 412), ('wendc30', 2880)]),
        ('звуковое устройство', [('pro_item', 62200), ('wends4', 100), ('wends4', 101)]),
    ]:
        for n, i in parts:
            if word.lower() not in (game if n in game else sections)[n][i].lower():
                errors.append((n, i, 'нет ожидаемого названия', word))
    # 151/191 намеренно различаются. Только в дороге путь назван единственным.
    for i, j in [(150, 190), (152, 192), (178, 218)]:
        if sections['mrndc21'][i] != sections['wendc24'][j]:
            errors.append(('mrndc21', i, 'сверить приветствие с WENDC24', j))
    # У Чачика 272 идет между двумя суммами. В 38:270 начало пустое.
    cases = {
        3: [(250,251), (252,253), (260,261), (262,263), (270,271), (280,281),
            (282,283), (290,291), (810,811)],
        6: [(790,791), (792,793), (794,795), (796,797), (800,801), (802,801),
            (803,804), (820,821), (822,823), (824,825), (830,831), (832,833),
            (834,835), (1190,1191), (1192,1193), (1194,1195), (1196,1197)],
        7: [(780,781)],
        9: [(770,771), (1000,1001)],
        12: [(250,251), (252,251), (253,254), (260,261), (290,291), (371,372),
             (390,391), (400,401), (420,421), (700,701), (702,703), (751,752), (753,754)],
        30: [(650,651), (670,671), (700,702), (701,702), (1990,1991),
             (2010,2012), (2011,2012)],
        38: [(270,271), (273,274), (500,501), (503,504), (630,631), (634,635)],
    }
    for n, pairs in cases.items():
        name = f'wendc{n}'
        w = sections[name]
        for i, j in pairs:
            text = w[i] + '150' + w[j]
            if (not re.search(r'(?:^| |\$)150(?: \S|[,.!?])', text)
                    or list(problems(name, -1, '', text))):
                errors.append((name, i, j, 'цена', text))
    w = sections['wendc3']
    if not ('150' + w[272] + '200' + w[273]).startswith('150 крышек ') or not (
            w[272].endswith(' ') and w[273].startswith(',')):
        errors.append(('wendc3', 272, 'торг за лекаря'))
    w = sections['wendc30']
    for i in [703, 2013]:
        for j in [i + 2, i + 3]:
            text = w[i] + '21' + w[i+1] + '33' + w[j]
            if ' 21 и еще 33 за ' not in text or list(problems('wendc30', -1, '', text)):
                errors.append(('wendc30', i, j, 'две цены за лечение', text))
    w = sections['wendc46']
    for i in range(112, 118):
        text = w[110] + '2' + w[111] + w[i] + w[118] + '12' + w[119]
        if not re.fullmatch(r'Устройство 2\. Идите на [а-я-]+\. До цели: 12 ярд\.', text):
            errors.append(('wendc46', i, 'направление и расстояние', text))


def check_ncr(sections, game, errors):
    """Общие сведения у разных собеседников и стыки в собранных MSG."""
    for i, j in [(633, 1125), (634, 1126), (635, 1127), (636, 1129), (637, 1130), (638, 1131)]:
        if sections['ncrc3'][i] != sections['ncrc20'][j]:
            errors.append(('ncrc3', i, 'сверить доклад об Убежище с NCRC20', j))
    for word, parts in [
        ('Xj8_hB37k', [('ncrc3', 113), ('pro_item', 83601)]),
        ('Хансон', [('ncrc3', 101), ('scrname', 1641), ('pro_crit', 64900), ('quests', 400)]),
        ('Дэнверса', [('ncrc3', 150), ('quests', 401)]),
        ('Трой Кравиц', [('ncrc7', 210), ('scrname', 1649)]),
        ('Босуэлл', [('ncrc20', 106), ('scrname', 1922), ('quests', 412)]),
        ('травматологический набор', [('ncrc21', 213), ('pro_item', 70400)]),
        ('Снейка', [('pro_scen', 257201), ('quests', 403)]),
        ('Турске', [('ncri3', 102), ('wendc5', 200), ('dgc26', 421)]),
        ('Фламбе-450', [('ncri12', 260), ('pro_item', 66001), ('pro_item', 1101), ('pro_item', 40001)]),
        ('Элайас', [('ncrc5', 200), ('quests', 409), ('pro_crit', 62700), ('scrname', 1687)]),
    ]:
        for key, i in parts:
            if word.lower() not in (game if key in game else sections)[key][i].lower():
                errors.append((key, i, 'нет ожидаемого названия', word))
    if sections['ncrc3'][113] != game['pro_item'][83601]:
        errors.append(('ncrc3', 113, 'описание записки отличается от PRO_ITEM 83601'))
    # Проверяем улику и в других локациях, даже пока там переведена только эта ветка.
    khans = fields(OUT/'dialog/khansc8.msg')
    if ('две буквы "Н"' not in game['pro_item'][59401]
            or any('НН' not in khans[i] for i in (203, 206, 222, 226, 232))
            or 'Нескончаемая Нега' not in sections['ncrc5'][620]
            or 'Небесной Негой' not in sections['ncrc5'][640]):
        errors.append(('ncrc5', 620, 'сверить инициалы городов на нашивке'))
    snake = sections['ncrc9']
    for j, prices in SNAKE_PRICES.items():
        for i, price in prices.items():
            s = snake[i] + str(price) + snake[j]
            if not s.endswith(f'[${price}]') or list(problems('ncrc9', -1, '', s)):
                errors.append(('ncrc9', i, 'составная цена', s))
    if ' 30 баксов ' not in snake[570] + '30' + snake[571] or '[$200]' not in snake[1223]:
        errors.append(('ncrc9', 570, 'цены за комнату в разных ветках'))
    # Эти сочетания следуют из самих MSG. Вызов скриптом не подтвержден.
    for key, pairs in [('ncrc9', [(1006, 1007), (1026, 1027), (1072, 1073)]),
                       ('ncrc25', [(411, 412), (413, 414), (542, 543)])]:
        for i, j in pairs:
            s = sections[key][i] + 'Саша' + sections[key][j]
            if not re.search(r'\S Саша(?:[.,!]| \S)', s) or list(problems(key, -1, '', s)):
                errors.append((key, i, 'возможная подстановка имени', s))
    if not sections['ncri25'][109].startswith(' попадает '):
        errors.append(('ncri25', 109, 'подстановка имени попавшего в ловушку'))
    xp = sections['ncri16']
    if ' 100 очков опыта' not in xp[103] + '100' + xp[104]:
        errors.append(('ncri16', 103, 'подстановка очков опыта'))
    for key, start in [('ncri12', 230), ('ncri16', 240)]:
        for i in [start, start + 1]:
            if not sections[key][i].endswith('C:\\Status\\'):
                errors.append((key, i, 'путь к посланию Избранного'))


def check_vegas(sections, game, errors):
    """Проверить фразы, которые нельзя оценить по одному полю MSG."""
    def joined(name, first, insert, last, expected):
        body = sections[name][first] + insert + sections[name][last]
        if (expected not in body or len(body.encode('cp1251')) >= 1024
                or list(problems(name, -1, '', body))):
            errors.append((name, first, last, 'подстановка', body))

    for i, amount in [(370, 500), (460, 1000)]:
        joined('lvc7', i, str(amount), i+1, f' {amount} крышек.')
    for i in (251, 2500):
        joined('lvc12', 250, '3000', i, '$3000 - такова цена.')
    joined('lvc12', 311, '3000', 312, '[Заплатить $3000]')
    for i in (282, 292):
        weapon = game['pro_item'][2400]
        joined('lvc113', i, weapon, i+1, f'[Отдать оружие - {weapon}]')
    for i, price in [(360, 15), (390, 25), (400, 25), (510, 120), (520, 100),
                     (530, 110), (550, 90), (560, 90), (580, 90), (590, 150),
                     (614, 100), (641, 100)]:
        joined('lvc121', i, str(price), i+1, f' {price} крышек')
    pam = sections['lvc121']
    joined('lvc121', 420, '60' + pam[421] + '50' + pam[422] + '30', 423,
           ' 60 крышек за женщину, 50 за мужчину или 30 крышек')
    joined('lvc121', 610, '200' + pam[611] + '100', 612,
           ' 200 крышек, если угощаешь ты, и 100 крышек')

    # GVAR 1353 хранит смещение клички относительно 1000. Исключаем заголовки.
    ring = sections['lvc36']
    for i in (*range(1001, 1049), *range(1051, 1091), *range(1101, 1109)):
        nick = ring[i]
        for first in (151, 153, 155, 157, 430, 450, 460, 530, 570, 572, 610, 630, 650, 670):
            joined('lvc36', first, nick, first+1, ' ' + nick)
        for last in (341, 342):
            joined('lvc57', 340, nick, last, ' - ' + nick + '!')

    for name, i, word in [
            ('lvc2', 212, 'Клевер'), ('lvc5', 320, 'Клевер'), ('lvc5', 330, 'Клевер'),
            ('lvc15', 460, 'Мидас'), ('lvc28', 315, 'Мидас'), ('lvc28', 530, 'Мидас'),
            ('lvc32', 240, 'Мидас'), ('lvc48', 460, 'Мидас'),
            ('lvc49', 104, 'Uijsuffo'), ('lvc49', 2090, 'Uijsuffo'),
            ('lvc49', 350, 'Thirteen'), ('lvc49', 360, 'Thirteen'),
            ('lvc22', 952, 'сердце от торговцев органами'), ('lvc22', 953, 'сердце из Убежища 22'),
            ('lvc51', 400, '400 крышек'), ('lvc51', 411, '800 крышек'),
            ('lvc120', 471, 'тук-тук'), ('lvc120', 480, 'пересадка сердца'),
            ('lvc48', 441, 'не набирают бойцов')]:
        if word not in sections[name][i]:
            errors.append((name, i, 'проверить подсказку', word))
    for key, _, raw in MSG.findall((TEXT/'dialog/lvi52.msg').read_bytes()):
        i = int(key)
        if 601 <= i <= 605 and re.findall(rb'[0-9-]+', raw) != re.findall(
                rb'[0-9-]+', sections['lvi52'][i].encode('cp1251')):
            errors.append(('lvi52', i, 'кнопки замка'))
    for name, other, numbers in [
            ('lvc53', 'mrndc35', range(100, 106)),
            ('lvc67', 'mrndc36', sections['lvc67']),
            ('lvc68', 'lvc68b', range(200, 232)),
            ('lvc68c', 'lvc68d', range(100, 103))]:
        for i in numbers:
            if sections[name].get(i, '').strip() != sections[other].get(i, '').strip():
                errors.append((name, i, 'сверить с', other))
    if 'шпионок' in game['quests'][502] or 'налетов' in game['quests'][517]:
        errors.append(('quests', 'проверить Уокер и поставки Радангелов'))
    for a, b in [(95001, 96201), (95101, 96101), (95401, 95501)]:
        if game['pro_item'][a] != game['pro_item'][b]:
            errors.append(('pro_item', a, b, 'описания одного предмета'))


def check_khans(sections, game, errors):
    """Числовые вставки, части фраз и копии радиопереговоров в разных MSG."""
    for k, a, b, sample, fragment in [
            ('khansc2', 439, 440, '20', 'человек 20 под ружьем'),
            ('khansc35', 268, 269, '21', 'здесь 21 человек'),
            ('khansc37', 274, 275, '5', 'дней 5 в пути'),
            ('khansi14', 213, 2130, '22', 'человек 22 как минимум'),
            ('khansm1', 213, 2130, '22', 'человек 22 как минимум'),
            ('khansc35', 248, 244, '', 'добротой. У кого'),
            ('khansc37', 235, 236, '', 'удачи! И спасибо'),
            ('khansi18', 206, 207, '', 'повнимательнее. Ничего'),
            ('khansi18', 206, 208, '', 'повнимательнее. Чуть'),
            *(('khansi16', 100, 101, str(n), f' {n} из 5.') for n in range(1, 6))]:
        line = sections[k][a] + sample + sections[k][b]
        if (fragment not in line or list(problems(k, -1, '', line))
                or len(line.encode('cp1251')) >= 1024
                or k == 'khansi18' and not (line.startswith('[') and line.endswith(']'))):
            errors.append((k, a, b, 'проверить собранную фразу', line))

    radio = fields(OUT/'dialog/ziradio.msg')
    common = sections['khansm1']
    for n in [*range(99, 104), *range(200, 219)]:
        if common[n if n < 200 else n+300] != radio[n]:
            errors.append(('ziradio', n, 'сверить с KHANSM1'))
    for n, line in sections['khansi14'].items():
        if n not in (100, 211, 215, 216, 218, 219, 251) and line != common[n]:
            errors.append(('khansi14', n, 'сверить с KHANSM1'))
    if radio[212] + 'Саша' + radio[213] != (
            '[Сквозь жуткий треск пробивается знакомый голос.] Говорит Каган. '
            'Саша, у меня для тебя дело. Живо ко мне. Каган, конец связи.'):
        errors.append(('ziradio', 212, 213, 'вызов Десницы по рации'))
    for n in [*range(201, 206), *range(300, 310)]:
        if sections['khansc27'][n] != sections['mrndc6'][n]:
            errors.append(('mrndc6', n, 'сверить с KHANSC27'))
    for k, a, b in [('khansc2', 300, 390), ('khansc15', 250, 2500),
                    ('khansc15', 281, 2810), ('khansc15', 300, 3000),
                    ('khansc15', 320, 3200)]:
        if sections[k][a] != sections[k][b]:
            errors.append((k, a, b, 'расхождение повторной реплики'))
    for k, n, word in [
            ('khansc37', 234, 'несколько дней'), ('khansc37', 260, 'недели через три'),
            ('khansc2', 600, 'два часа'), ('khansi14', 230, '72 часа'),
            ('khansc2', 591, 'Гэри'), ('khansc2', 590, 'Ательстону'),
            ('khansi18', 203, 'три недели'), ('khansi18', 208, 'БС, снар.'),
            ('khansc2', 1011, 'Десница Кагана'), ('khansc2', 1012, 'Десница Кагана'),
            ('pro_item', 66401, 'Бейкерсфилд-Пойнт'), ('pro_item', 60300, 'Ательстона'),
            ('pro_crit', 77100, 'Шанайя'), ('scrname', 1694, 'Хозяин Ямы')]:
        if word not in (game if k in game else sections)[k][n]:
            errors.append((k, n, 'проверить подсказку', word))


def check_v22(sections, game, errors):
    """Проверяем строки с краевыми пробелами в собранных MSG Убежища 22."""
    def same(a, b, keys):
        for i in keys:
            if sections['v22'+a][i] != sections['v22'+b][i]:
                errors.append(('v22'+a, i, 'разные варианты общей строки', 'v22'+b))

    for k in ('c2', 'c4', 'c5'):
        same(k, 'm2', sections['v22'+k])
    same('c4', 'c8', range(300, 320))
    same('i9', 'i17', sections['v22i9'])
    same('i4', 'c15', range(130, 136))
    same('i10', 'c14', [20, 21, 22, 24])  # В I10 23 есть ещё фраза о Гринвуд.
    same('c1', 'c6', (i for i in sections['v22c6'] if 600 <= i <= 634))
    same('c16', 'c18', (103, 104))
    same('s1', 's2', (101, 102, 103, 106, 107, 109, 110))
    a, d = sections['v22c14'], sections['v22c15']
    if any('CecilBusby' not in a[i] for i in (500, 570)):
        errors.append(('v22c14', 'пароль Бейли'))
    if not d[1573].endswith('[Напасть]') or 'Бешеные Псы' not in d[1572]:
        errors.append(('v22c15', 'проверить переходы из node138 к node997 и node139'))

    samples = []
    for i, noun in enumerate(('стимуляторы', 'батарейки', 'монеты'), 791):
        samples.append(('v22c14', i, a[790]+a[i], 'взамен эти '+noun))
    samples.append(('v22c14', 801, a[800]+a[801]+a[802], ', Десница Кагана.'))
    for i, place in enumerate(('в Уэндовер', 'к Ханам', 'в Сидар-Сити', 'в Лас-Вегас'), 18441):
        samples.append(('v22c15', i, d[1844]+d[i]+d[1845], 'вас '+place+' в любое'))
    lift, panel, chamber = (sections['v22'+n] for n in ('s1', 'i17', 'i6'))
    for i, level in enumerate((3, 2, 1, 4), 1051):
        samples.append(('v22s1', i, lift[105]+lift[i], f'уровень: {level} - '))
    for n in (1, 2, 5, 21):
        samples.append(('v22i6', 506, chamber[506]+str(n)+chamber[507], f'уже {n} ч.'))
    if any(panel[i] != 'CecilBusby' for i in (201, 222)):
        errors.append(('v22i17', 'пароль на терминале'))
    for n, initial in enumerate(('Од', 'Дв', 'Тр', 'Че', 'Пя', 'Ше', 'Се', 'Во', 'Де'), 1):
        for i in (n, n+10):
            if not panel[i].startswith(initial) or not panel[i].endswith(' ') or panel[310+n] != str(n):
                errors.append(('v22i17', i, 'подсказка к выбору цифры', n))
    for ids in ((1, 12, 3, 14, 5), (16, 7, 18, 1, 11)):
        hint = ''.join(panel[i] for i in ids)
        samples.append(('v22i17', 310, panel[310]+hint+panel[3100], '] '+hint+'- введите'))
    for i, levels in enumerate(((1,), (2,), (3,), (1, 2), (2, 3), (1, 3), (1, 2, 3)), 271):
        choice, result = panel[2700]+panel[i]+panel[2701], panel[290]+panel[i+20]
        samples.append(('v22i17', i, choice, 'выбор: '+panel[i].strip()+'. Чтобы'))
        samples.append(('v22i17', i+20, result, 'на уров'))
        if (tuple(map(int, re.findall(r'\d+', result))) != levels
                or (i != 277 and tuple(map(int, re.findall(r'\d+', choice))) != levels)):
            errors.append(('v22i17', i, 'зоны подачи газа', choice, result))
    for name, i, line, expected in samples:
        if expected not in line or list(problems(name, -1, '', line)) or len(line.encode('cp1251')) >= 1024:
            errors.append((name, i, 'составная фраза', line))
    if 'пленниц' not in game['quests'][705] or game['scrname'][1927] != 'Пленница':
        errors.append(('v22c8', 'сверить обозначение пленниц с журналом'))
    disks = fields(OUT/'game/pipboy.msg')
    for n in range(3):
        if disks[400+n].strip() != game['pro_item'][45800+n*100].strip():
            errors.append(('pipboy', 400+n, 'заголовок переписки Гринвуд'))


def check_groom(sections, game, errors):
    """Грум-Лейк. Вставки из INT и улики в разных ветках сюжета."""
    def joined(name, start, end, value, sample):
        part = sections[name]
        line = part[start] + str(value) + part[end]
        if sample not in line or list(problems(name, -1, '', line)):
            errors.append((name, start, 'подстановка числа', line))

    for name, amounts in GROOM_AMOUNTS.items():
        for start, end, value in amounts:
            joined(name, start, end, value, f' {value} крышек]')
    joined('groomc9', 590, 591, 100, '$100 или')
    joined('groomc15', 490, 491, 1000, ' 1000. ')
    for start, price in ((500, 1500), (510, 750)):
        joined('groomc15', start, start+1, price, f' {price} крышек,')
    joined('groomc55', 110, 111, 12, ' 12 ярд.]')
    joined('groomi20', 210, 211, 3, ' 3. Уровень')

    def same(a, b, numbers, offset=0):
        for i in numbers:
            if sections[a][i] != sections[b][i+offset]:
                errors.append((a, i, 'разные варианты общей строки', b, i+offset))

    same('groomi1', 'groomi23', sections['groomi1'])
    same('groomc49', 'groomc53', range(170, 180), -10)
    same('groomc49', 'groomc53', range(1010, 1020))
    for other in ('groomc66', 'mrndc59'):
        same('groomc51', other, (100, 101, 102, 170, 172, 174, *range(180, 188)))
    same('groomc66', 'mrndc59', [173])
    billy = sections['groomc8']
    if (any('золот' in billy[i] for i in (674, 691)) or 'золотые часы' not in billy[700]
            or 'золот' not in billy[701]):
        errors.append(('groomc8', 700, 'первым про золото проговаривается Билли'))
    for i in (690, 2050):
        if 'восемь желез' not in sections['groomc9'][i] or '500 крышек' not in sections['groomc9'][i]:
            errors.append(('groomc9', i, 'условия сделки с Энн'))
    burken = sections['groomc21']
    if (burken[203] != burken[213] or burken[203].strip() not in sections['groomc31'][470]
            or 'Нет, такого не бывает' not in burken[340]):
        errors.append(('groomc21', 203, 'пароль Джеймса и отзыв Беркена'))
    terminal = sections['groomi27']
    if any(terminal[111].strip() not in s for s in (sections['groomc30'][350], terminal[121])):
        errors.append(('groomi27', 111, 'аварийный пароль Тула'))
    for i, person in ((805, 'Джейсону'), (817, 'Джеймсу')):
        if person not in game['quests'][i]:
            errors.append(('quests', i, 'кому вернуть останки', person))
    disks = fields(OUT/'game/pipboy.msg')
    for i, item in ((406, 19000), (407, 93400), (408, 91400)):
        if disks[i].strip() != game['pro_item'][item].strip():
            errors.append(('pipboy', i, 'название голодиска из Зоны 51', item))
    for i, name in ((7000, 'Стинсона'), (8000, 'Роу'), (9000, 'Ксенон')):
        title = ' '.join(disks.get(n, '').strip() for n in range(i, i+3))
        if name not in title:
            errors.append(('pipboy', i, 'заголовок на первой странице', title))
    areas = fields(OUT/'game/map.msg')
    if any(areas[i].strip() != 'Старый торговый пост' for i in (389, 390, 391, 1518)):
        errors.append(('map', 1518, 'место охоты и засады'))
    if any('торговом посту' not in game['quests'][i] for i in (816, 822)):
        errors.append(('quests', 822, 'название торгового поста в заданиях'))
    # В комментированных черновиках другой состав гарнизона и срок встречи.
    # В fields ключ соответствует последней, действующей записи MSG.
    for i in (250, 1020):
        if 'семь бойцов' not in sections['groomc28'][i]:
            errors.append(('groomc28', i, 'численность гарнизона в действующей версии'))
    for i in (690, 692, 702, 740, 742, 750, 752, 762):
        if 'завтра' in sections['groomc37'][i].lower():
            errors.append(('groomc37', i, 'срок из старого варианта Джен'))


def check_sands(sections, game, errors):
    """ГАКС, аварийное питание и строки, которые скрипты берут из общих MSG."""
    gax, orrell = sections['sandsc3'], sections['sandsc6']
    if gax[873].strip() != 'Мир.' or '5.85' not in gax[350] or '2,1%' not in gax[1270]:
        errors.append(('sandsc3', 'ответ ГАКСу, версия или вероятность ошибки'))
    codes = re.findall(r'0x[0-9A-F]+', gax[1210])
    if codes != ['0xAB01', '0xDB2A', '0xCC16', '0xF1B2', '0xBEA1', '0xED209']:
        errors.append(('sandsc3', 1210, 'коды команд роботов', codes))
    for i in (1211, 1230, 1280):
        if '0xBEA1' not in gax[i]:
            errors.append(('sandsc3', i, 'команда атаки'))
    for i, word in ((922, 'нок'), (931, 'Дома'), (942, 'Хрю'), (943, 'дома')):
        if word not in gax[i]:
            errors.append(('sandsc3', i, 'ответ в детском интерфейсе'))
    for i in (410, 1100, 1101):
        if '26-' not in orrell[i]:
            errors.append(('sandsc6', i, 'канал рации'))
    for i in (460, 490, 600, 1260, 1330):
        if not re.search(r'трет(?:ий|ьем) уров', orrell[i]):
            errors.append(('sandsc6', i, 'уровень управления роботами'))
    # Эти два стыка есть только в заготовках MSG, без узлов в текущем INT.
    for i in (951, 1433):
        line = orrell[i] + 'Саша' + orrell[i+1]
        if not re.search(r' Саша(?:\. | - )', line) or list(problems('sandsc6', -1, '', line)):
            errors.append(('sandsc6', i, 'имя в запасной ветке', line))

    timer = sections['sandsm1']
    for m in (1, 2, 5):
        for sec in (0, 1, 21):
            line = str(m) + timer[114 if m == 1 else 112] + str(sec) + timer[115 if sec == 1 else 113]
            if line != f'{m} мин. {sec} сек. до самоуничтожения.':
                errors.append(('sandsm1', 112, 'обратный отсчёт', line))
    power = sections['sandsi5']
    for a, b in ((200, 300), (201, 301), (202, 302), (205, 310), (206, 340), (208, 251)):
        if power[a] != power[b]:
            errors.append(('sandsi5', a, 'расхождение с повтором', b))
    for k in ('sandsi8', 'sandsi10', 'sandsi13'):
        if sections[k][101] != sections['sandsi7'][101]:
            errors.append((k, 101, 'подсказка к лифту'))
    for i, j in enumerate((106, 109, 110, 111), 1):
        lift = sections['sandsi4']
        if lift[100+i] != f'Уровень {i}' or lift[j] != f'Выбран уровень {i}.':
            errors.append(('sandsi4', j, 'номер уровня'))
    if '25%' not in sections['sandsi21'][210]:
        errors.append(('sandsi21', 210, 'минимальная мощность поля'))
    if (game['pro_item'][44000].strip() != 'Биогель'
            or any('биогел' not in sections['sandsc11'][i].lower() for i in range(110, 114))):
        errors.append(('pro_item', 44000, 'название биогеля у Габриэль'))
    if any('Лиги Вермиллиона' not in sections['sandsm1'][i]
           for i in (300, 301, 302)):
        errors.append(('sandsm1', 300, 'название Лиги'))
    generic = fields(OUT/'dialog/generic.msg')
    if generic[100] + '25' + generic[101] != 'Вы получаете 25 ед. опыта.':
        errors.append(('generic', 100, 'подстановка опыта'))
    doors = fields(OUT/'dialog/zimrdoor.msg')
    for i, value in sections['sandsi12'].items():
        if doors.get(i) != value:
            errors.append(('zimrdoor', i, 'сообщение двери в SANDSI9 и SANDSI12'))
    for k, numbers in [('generic', (105, 106, 107)), ('sandsi16', (101, 103)),
                       ('sandsi15', (103, 108, 110, 113, 115)), ('rsemit1a', (103, 108, 110, 113, 115))]:
        for i in numbers:
            line = 'Саша' + (generic if k == 'generic' else sections[k])[i]
            if not re.match(r'Саша [а-я]', line) or list(problems(k, -1, '', line)):
                errors.append((k, i, 'действие спутника', line))
    for i, fragment in sections['sandsi15'].items():
        other = sections['rsemit1a'][i]
        if i in (112, 113):
            if 'на время' not in other or 'на время' in fragment:
                errors.append(('rsemit1a', i, 'временное отключение поля'))
        elif fragment != other:
            errors.append(('sandsi15', i, 'сверить с излучателем RSEMIT1A'))


def check_cedar(sections, game, errors):
    """Сидар-Сити. Номера на кнопках, подстановки и условия развилок."""
    def expect(file, i, *words):
        line = (game if file in game else sections)[file][i]
        for word in words:
            if word not in line:
                errors.append((file, i, 'проверить', word, line))

    # Порядок приёма устройств и получателей портфеля различается.
    expect('cedc1', 292, 'поврежденное устройство')
    expect('cedc1', 293, 'целое устройство')
    for i in (222, 242, 262):
        expect('cedi17', i, 'Уэзерсу' if i == 262 else 'Андерсону')
    for i in (480, 490):
        expect('cedc11', i, '17-')
    expect('quests', 1214, '17-')
    expect('cedc35', 261, 'Джанет')
    expect('cedi1', 1032, 'Джанет')
    expect('scrname', 1523, 'Джанет')
    expect('pro_crit', 56200, 'Джанет')
    expect('cedc12', 250, 'плазменную винтовку', 'P94')
    expect('pro_item', 1500, 'Плазменная винтовка')
    expect('quests', 1210, 'плазменную винтовку', 'Ладьи')
    expect('cedc22', 480, 'плазменную винтовку')
    expect('cedc12', 260, '25 упаковками')
    expect('cedc23', 461, 'порванную Библию')
    expect('pro_item', 56000, 'Порванная Библия')
    expect('cedc27', 330, '"Турист"')
    for i in (501, 541, 2001, 2011):
        expect('cedc29', i, '"Турист"')
    expect('cedc29', 440, 'DKS-501', '.223')
    expect('cedc20', 342, '$2000')
    for i in (320, 340):
        expect('cedc74', i, '$2000')
    for k in ('cedc33', 'cedc35', 'cedc47'):
        if sections[k][110] != sections['cedc33'][110]:
            errors.append((k, 110, 'разные итоги зачистки станции'))
    # Сначала можно восстановить лифт или очистить шахту.
    expect('cedc57', 110, 'Осталось починить лифт')
    expect('cedi14', 105, 'Осталось добить')
    expect('cedi14', 106, 'Аарон Холмс')
    expect('cedc57', 111, 'Аарон Холмс', 'летунов')
    expect('pro_item', 92200, 'Универсальный чип управления')
    for file, i in [('cedi11', 112), ('cedi11', 114), ('cedi15', 111), ('cedi38', 103), ('cedi41', 410)]:
        expect(file, i, 'монтировк')
    for i in (110, 120):
        expect('cedi14', i, 'универсальный чип управления')
    for k in ('cedc16', 'cedc16c'):
        expect(k, 380, 'он сказал')
        expect(k, 381, 'она сказала')
        for i in (194, 195, 196, 197, 198, 199):
            if sections[k][i] != sections['cedc61'][i]:
                errors.append((k, i, 'реплика беженца в канализации'))
    terminal = sections['cedi1']
    # CEDI1C. Проверить соседние фразы при любом наборе обнаруженных симптомов.
    for i in range(811, 821):
        for j in range(i+1, 822):
            line = terminal[810] + terminal[i] + terminal[j]
            if not all(terminal[n].endswith('. ') for n in (810, i)) or list(problems('cedi1', i, '', line)):
                errors.append(('cedi1', i, j, 'диагностика', line))
    if terminal[810] + terminal[822] != 'Сканирование завершено. Вы здоровы.':
        errors.append(('cedi1', 822, 'диагностика без симптомов'))
    for i in range(1091, 1095):
        line = terminal[1090] + '100' + terminal[i]
        if 'AFC 100. ' not in line or list(problems('cedi1', i, '', line)):
            errors.append(('cedi1', i, 'число в досье Андерсона', line))
    # В CEDI13 обозначение группы с точкой дописывается из самого INT.
    for i, label in enumerate('ABCDE', 121):
        if sections['cedi12'][i] != 'Группа ' + label:
            errors.append(('cedi12', i, 'кнопка вагонеток', label))
        if i <= 123:
            line = sections['cedi13'][100] + label + '.'
            if not line.endswith(' ' + label + '.') or list(problems('cedi13', 100, '', line)):
                errors.append(('cedi13', 100, 'маркировка вагонетки', line))
    for i, letters in [(140, 'ABC'), (141, 'AC'), (160, 'CB'), (170, 'D'), (180, 'E')]:
        if ''.join(re.findall('[A-Z]', sections['cedi12'][i])) != letters:
            errors.append(('cedi12', i, 'группы вагонеток', letters))
    expect('cedi34', 210, '35953')
    for n, code in enumerate(('917b', '3x84', 'j137', '13n5')):
        if sections['cedi34'][221+n] != code:
            errors.append(('cedi34', 221+n, 'код поля', code))
        expect('cedi34', 230+n*10, code + ' отключено')
        expect('cedi34', 270+n*10, code + ' включено')
    for file, ids in [('cedi35', (103, 108, 110, 113, 115)), ('cedi41', (200, 201, 202, 203, 500, 501))]:
        for i in ids:
            line = 'Саша' + sections[file][i]
            if not re.match(r'Саша [а-я]', line) or list(problems(file, i, '', line)):
                errors.append((file, i, 'действие спутника', line))


def check_skrap(sections, game, errors):
    """Форт Скрап. Дубли часового, новобранцев и двери, условия сделок."""
    entrance = sections['skrapm1']
    for i, line in sections['skrapc10'].items():
        if entrance.get(i) != line:
            errors.append(('skrapm1', i, 'разные реплики часового', 'skrapc10', i))
    for n in range(4, 9):
        if sections[f'skrapc{n}'] != sections['skrapc2']:
            errors.append((f'skrapc{n}', 'расхождение с репликами новобранцев SKRAPC2'))
    door = fields(OUT/'dialog'/'MORI3.msg')
    for i in (100, 102):
        if entrance[200+i] != door[i]:
            errors.append(('skrapm1', 200+i, 'разные описания двери', 'mori3', i))

    for k, prices in (
        ('skrapc1', {220: 1000, 221: 1000, 224: 100, 225: 300, 226: 1000, 227: 1000}),
        ('skrapc11', {123: 10000, 125: 8000, 127: 8000, 128: 10000}),
    ):
        for i, price in prices.items():
            if re.findall(r'\d+', sections[k][i].replace(' ', '')) != [str(price)]:
                errors.append((k, i, 'сумма', price))
    for k, numbers in [('skrapc9', (209, 213)), ('skrapc11', (123, 131, 135))]:
        for i in numbers:
            if 'недел' not in sections[k][i]:
                errors.append((k, i, 'срок в одну неделю'))
    if ('сенсорного модуля' not in sections['skrapc11'][137]
            or game['pro_item'][66700] != 'Сенсорный модуль'
            or 'силовой брони' not in game['pro_item'][66701]):
        errors.append(('skrapc11', 137, 'сверить деталь с предметом 667'))
    caves = fields(OUT/'game'/'WORLDMAP.MSG')[364]
    if 'радиоактивные пещеры' not in caves or 'радиоактивные пещеры' not in sections['skrapm2'][100]:
        errors.append(('skrapm2', 100, 'сверить название с WORLDMAP 364'))


def check_morrow(sections, game, errors):
    """Радиосити. Развилки, дубли, панель управления поездами и таймер."""
    def expect(file, i, *words):
        line = (game if file in game else sections)[file][i]
        for word in words:
            if word not in line:
                errors.append((file, i, 'проверить', word, line))

    for pid, script, name in [(700, 1875, 'Доктор Морроу'), (701, 1876, 'Громила'),
                              (702, 1877, 'Дэвин Граск'), (704, 1880, 'Объект А'),
                              (906, 2333, 'Лили Пенроуз'), (907, 2334, 'Дикон'),
                              (908, 2335, 'Блейн'), (929, 2409, 'Малхолленд')]:
        expect('pro_crit', pid * 100, name)
        expect('scrname', script, name)
    expect('morc1', 272, 'и убили Кэссиди')
    expect('morc1', 273, 'чуть не убили Кэссиди')
    expect('morc1', 381, 'правда плохо')
    expect('morc1', 382, 'было плохо')
    expect('morc1', 581, 'КАК ::: ТЫ')
    expect('morc3', 341, 'голодиск')
    expect('morc3', 342, 'Братство')
    expect('morc3', 451, 'Война никогда не меняется')
    expect('morc7', 420, 'Туэле', 'Лиги Вермиллиона')
    expect('morc11', 330, 'объект А', 'психоусилител')
    expect('morc11', 360, 'Вик')
    expect('morc11', 420, game['pro_item'][12300].lower())
    expect('morc13', 250, 'шестью ракетами')
    expect('mori17', 100, 'Рукопашная', '5%')
    expect('mori23', 113, '13535797813')
    expect('mori24', 110, 'заточка')
    expect('mori33', 220, '54')
    expect('mrndc29', 175, 'Радиосити')
    # В парах исходных прототипов 17–28 женский персонаж идёт первым.
    for pid in range(17, 29):
        noun = 'рабыня' if pid % 2 else 'раб'
        if not re.search(r'\b' + noun + r'\b', game['pro_crit'][pid * 100], re.I):
            errors.append(('pro_crit', pid * 100, 'пол пленника', noun))
    expect('mi1', 320, '[PC]', 'объект А', 'Вик')
    expect('pro_item', 62000, 'Шкура мутанта')
    expect('pro_item', 62001, 'чан с ВРЭ')
    expect('pro_scen', 215400, 'Психоусилитель')
    expect('pro_scen', 215500, 'Психоусилитель')
    if 'шкуры' not in fields(OUT/'dialog'/'OBJ_DUDE.msg')[105]:
        errors.append(('obj_dude', 105, 'действие MI1.INT с предметом 620'))
    # Когда в двух файлах есть общие номера, отличаться должны лишь
    # перечисленные варианты. У конвоя и у терминала есть также свои ID.
    for left, right, different in [
            ('morc5', 'mori6', {100, 101, 102}), ('morc22', 'morc25', set()),
            ('morc17', 'mrndc29', {175, 204}), ('morc17', 'morc19', set()),
            ('mori8', 'mori31', set()), ('mori32', 'mori34', set()),
            ('mori22', 'mori28', {204, 212, 213, 270})]:
        a, b = sections[left], sections[right]
        diff = {i for i in a.keys() & b.keys() if a[i] != b[i]}
        if diff != different:
            errors.append((left, right, 'проверить общие реплики', sorted(diff ^ different)))
    for k, action, result in [('mori22', 'Перепрограммировать', 'ПЕРЕПРОГРАММИРОВАНА'),
                              ('mori28', 'Отключить', 'ОТКЛЮЧЕНА')]:
        expect(k, 204, action)
        for i in (212, 213, 270):
            expect(k, i, result)
        for i in (210, 211, 212, 213):
            expect(k, i, 'поля ОТКЛЮЧЕНЫ' if i % 2 else 'поля ВКЛЮЧЕНЫ')
    for k, indices in [('mori15', (101, 103)), ('moremit1', (103, 108, 110, 113, 115))]:
        for i in indices:
            if not re.match(' [а-я]', sections[k][i]):
                errors.append((k, i, 'стык после имени персонажа'))
    # Оригинал просит печатать каждую диагностическую строку отдельно.
    terminal = sections['mori1']
    for i, n in [(211, 3), (213, 3), (221, 3), (225, 2), (529, 4), (531, 3), (536, 3), (540, 2)]:
        if terminal[i].count('\n') != n:
            errors.append(('mori1', i, 'число переносов', n))
    for i in (221, 536):
        expect('mori1', i, '24 часа')
    # Буквы на кнопках и марки составов в обоих меню набраны латиницей.
    trains = [('A', 'T-Tec V200', 2), ('B', 'D-TALL-65', 3), ('C', 'GeOr-84', 1)]
    for offset, (letter, model, platform) in enumerate(trains):
        button = f'[{letter}] {model}'
        for start in (210, 250):
            expect('mori5', start, button)
            if sections['mori5'][start+offset+1] != button:
                errors.append(('mori5', start+offset+1, 'обозначение поезда', button))
        expect('mori5', 220+10*offset, model, f'Платформа {platform}')
    expect('mori5', 290, 'GeOr-84')
    # gl_morrowbomb выводит 110 отдельно, затем число, суффикс и вторую пару.
    timer = sections['morm2']
    for m in (1, 2, 5):
        for s in (1, 4, 11, 21):
            text = str(m) + timer[114 if m == 1 else 112] + str(s) + timer[115 if s == 1 else 113]
            if text != f'{m} мин. {s} сек.':
                errors.append(('morm2', 110, 'обратный отсчет', text))


def check_special(sections, game, errors):
    """Проверить связанные реплики, надгробия и оба меню стрельбища."""
    def expect(file, i, *words):
        line = (game if file in game else sections)[file][i]
        for word in words:
            if word not in line:
                errors.append((file, i, 'проверить', word, line))

    expect('apesc1', 101, 'Джорджа Тейлора')
    expect('plantc1', 101, game['pro_crit'][67400].strip() + 'а.')
    expect('plantc1', 217, 'Морроу')
    expect('cafec6', 105, 'Морроу')
    for n, script, field in [(1, 1703, 100), (2, 1704, 100), (3, 1705, 101),
                             (4, 1706, 102), (5, 1707, 101), (6, 1708, 101),
                             (7, 1823, 100), (8, 2602, 100), (9, 2627, 100)]:
        expect('cafec' + str(n), field, game['scrname'][script])
    for key, _, raw in MSG.findall((TEXT/'dialog/cafei1.msg').read_bytes()):
        i = int(key)
        if i in range(102, 177, 2) and i != 160:
            expect('cafei1', i, decode(raw).partition(':')[2].strip())
    expect('cafei1', 160, 'здравого смысла')
    expect('foolc1', 210, '1334')
    expect('foolc1', 230, '1337')
    expect('foolc2', 240, '"Нет"', sections['foolc2'][250].strip())
    expect('pitchase', 510, 'Дедов Мосол')
    expect('doppc1', 370, 'покойник')
    expect('doppc1', 371, 'покойница')
    expect('doppc1', 470, 'поджелудочный оргазм')
    # Вариант без собственного INT сверяем с FARMC1, включая пробел перед именем.
    farm, other = sections['farmc1'], sections['mrndc9']
    for i in farm.keys() & other.keys():
        if i != 290 and farm[i] != other[i]:
            errors.append(('mrndc9', i, 'расхождение с FARMC1'))
    expect('farmc1', 290, 'пожалуйста')
    expect('farmc1', 321, 'отец умирает')
    expect('farmc1', 322, 'отец недавно умер')
    expect('farmc1', 365, 'ведро молока')
    expect('zmfirang', 100, '2 ОД', '100 фунтов')
    target = sections['zitarget']
    for lane in range(9):
        n = 220 + lane * 10
        if lane < 8:
            expect('zitarget', 201 + lane, f'Дорожка {lane} [{1+lane}]')
            expect('zitarget', n, f'дорожка {lane}.')
        else:
            expect('zitarget', 209, 'Все дорожки [9]')
            expect('zitarget', n, 'все дорожки')
        for action in range(1, 8):
            if target[n+action] != target[220+action]:
                errors.append(('zitarget', n+action, 'разные команды для дорожек'))
    expect('zitarget', 210, '[0]')
    gear = sections['ziwepcmp']
    for i in range(8):
        expect('ziwepcmp', 211+i, f'Уровень {i} - ')
    for i in range(122, 128):
        if gear[i] != gear[i+109]:
            errors.append(('ziwepcmp', i, 'класс в заголовке и в списке'))
    for i in range(131, 143):
        if gear[i] != gear[i+110]:
            errors.append(('ziwepcmp', i, 'подкласс в заголовке и в списке'))
    # В node004 один и тот же пункт 253 ведёт к подклассам 12 и 13, а 254 к 14.
    expect('ziwepcmp', 253, gear[143], gear[144].lower())
    expect('ziwepcmp', 254, gear[145])
    status = ''.join(gear[i] for i in (110, 112, 146, 120, 122, 146, 128, 129, 147))
    if status != 'Уровень: 0 / Класс: Рукопашная / Подкласс: нет // ':
        errors.append(('ziwepcmp', 110, 'сборка строки фильтров', status))
    expect('ziwepcmp', 270, 'DEBUG', '10 единиц', '20 за атаку', 'средней дистанции')
    if re.findall(r'^(\d)\. ', gear[270], re.M) != list('012345'):
        errors.append(('ziwepcmp', 270, 'пункты инструкции'))
    check_range_items(gear, game['pro_item'], errors)


def check_items(game, errors):
    """Повторы и связанные улики. Числа из самих PRO проверяет check_items.py."""
    items = {i: s.strip() for i, s in game['pro_item'].items()}
    for pid, script in ((331, 1196), (499, 1247), (516, 1304), (562, 2222),
                        (657, 2081), (671, 1894), (824, 2027), (849, 1743)):
        if items[pid*100] != game['scrname'][script].strip():
            errors.append(('pro_item', pid*100, 'название отличается от SCRNAME', script))
    disks = fields(OUT/'game/pipboy.msg')
    for pid, disk in ((302, 403), (303, 405), (294, 420)):
        if items[pid*100] != disks[disk].strip():
            errors.append(('pro_item', pid*100, 'название отличается от Пип-Боя', disk))
    for a, b in ((47, 642), (91, 644), (292, 496), (293, 497), (409, 645),
                 (682, 683), (950, 962), (951, 961), (954, 955)):
        for offset in (0, 1):
            if items[a*100+offset] != items[b*100+offset]:
                errors.append(('pro_item', a*100+offset, 'повтор предмета', b*100+offset))
    if items[57100] != items[67600] or items[57101] != items[67601] + ' Мин. СЛ 5.':
        errors.append(('pro_item', 67601, 'улика и боевой револьвер Хардина'))
    for i, words in ((49901, ('правым глазом', 'Красноречие')), (51601, ('левым глазом', 'Доктор')),
                     (22500, ('Кошачья лапка',)), (47100, ('Гроздья гнева',)),
                     (67401, ('пистолет', 'из охотничьей винтовки', '.223', 'Миранда')),
                     (72701, ('торговцев органами', 'Кэссиди')), (84601, ('Йохана Джейкобса', 'Кэссиди')),
                     (45301, ('KSLJKJ: Ken-Lee-97313', 'TIUASPO- Lo-Shi-S12908', 'INTLVR- Dnky-Pnch-98790')),
                     (46601, ('TCHAIKOVSKY',))):
        if not all(word in items[i] for word in words):
            errors.append(('pro_item', i, 'проверить описание или название', words))


def check_range_items(gear, items, errors):
    """Прочитать только прямые вызовы кнопок и выдачи в поставляемом ZIWEPCMP.INT."""
    data = (TEXT.parent.parent / 'scripts/ziwepcmp.int').read_bytes()
    # giq_option без условия интеллекта: номер файла, ID текста, процедура, 50.
    push = rb'\xc0\x01'
    number = push + rb'(.{4})'
    options = re.findall(push + rb'\x00\x00\x07\x64' + number + number +
                         push + rb'\x00\x00\x00\x32\x81\x1f', data, re.S)
    # w001..w118 сохраняют PID предмета, PID заряда и количество в переменных 8–10.
    assignment = b''.join(number + push + b'\0\0\0' + bytes([i]) + rb'\x80\x13'
                          for i in (8, 9, 10))
    found = set()
    for msg, proc in options:
        i = int.from_bytes(msg, 'big')
        if i < 293:
            continue
        entry = 46 + 24 * int.from_bytes(proc, 'big')
        start = int.from_bytes(data[entry+16:entry+20], 'big')
        match = re.match(rb'\x80\x2b' + assignment, data[start:start+44], re.S)
        if not match:
            errors.append(('ziwepcmp', i, 'не удалось прочитать выдачу'))
            continue
        pid, ammo, count = [int.from_bytes(b, 'big', signed=True) for b in match.groups()]
        if i == 3510 and pid == 821 and i not in gear:
            continue  # Рад-посох. В оригинальном MSG нет поля 3510.
        found.add(i)
        suffix = {2980: ' (не зажжен)', 2981: ' (зажжен)',
                  397: ' (уникальный пистолет калибра .223)'}.get(i, '')
        if gear.get(i) != items[pid*100] + suffix:
            errors.append(('ziwepcmp', i, 'проверить название предмета', pid))
        if ammo != -1 and (count <= 0 or not items.get(ammo*100) or not items.get(ammo*100+1)):
            errors.append(('ziwepcmp', i, 'проверить боеприпасы', ammo))
    if found != set(range(293, 407)) | {2980, 2981, 3080}:
        errors.append(('ziwepcmp', 'проверены не все 117 названий', len(found)))


def check_encounters(sections, game, errors):
    """Проверить связанные реплики случайных встреч по собранным MSG."""
    def expect(file, i, *words):
        line = sections[file][i]
        for word in words:
            if word not in line:
                errors.append((file, i, 'проверить', word, line))

    def same(file, i, j, other=None):
        if sections[file][i].strip() != sections[other or file][j].strip():
            errors.append((file, i, 'расхождение с повтором', other or file, j))

    # В оригинале оба ответа с номером 262 активны. Словарь по ID теряет один.
    bob = (OUT / 'dialog/MRNDC19.MSG').read_bytes()
    options = [body.decode('cp1251').strip() for i, _, body in MSG.findall(bob) if int(i) == 262]
    if options != ['Да и ты пошел на хрен.', 'Дай-ка еще разок взглянуть...']:
        errors.append(('mrndc19', 262, 'две разные реплики по порядку', options))
    # Для этих двух представлений имя вставлено вручную, INT с такой сборкой нет.
    for file, i, expected in [('mrndc8', 211, 'Приятно познакомиться, Шеб. Меня зовут Саша.'),
                              ('mrndc39', 202, 'Привет. Меня зовут Саша. А ты кто?')]:
        line = sections[file][i] + 'Саша' + sections[file][i + 1]
        if line.strip() != expected:
            errors.append((file, i, 'представление героя', line))

    cities = ['Дейглоу', 'Уэндовер', 'Сидар-Сити', 'Грум-Лейк', 'Лас-Вегас', 'НКР-15']
    for n, j in enumerate((213, 214, 218, 217, 216, 215)):
        if (sections['ectrvlr'][107+n].strip() != cities[n] or
                not sections['ectrvlr'][115+2*n].lstrip().startswith(cities[n]) or
                sections['mrndc27'][j].strip() != cities[n] + '.'):
            errors.append(('ectrvlr', 107+n, 'метка на карте', cities[n], 'mrndc27', j))
    expect('ectrvlr', 125, '\n')
    expect('mrndc27', 260, 'Темным городом')
    expect('mrndc27', 290, 'северо-западу', 'Элко')
    for n in range(3):
        same('mrndc27', 235+n, 300+n)
    same('mrndc24', 168, 150, 'mrndc31')
    for i, j in [(222, 253), (223, 254), (230, 251), (230, 271)]:
        same('mrndc24', i, j)
    for start in range(250, 281, 10):
        for n in range(5):
            same('mrndc7', 240+n, start+n)
    same('mrndc8', 220, 240)
    for i, item in [(221, 11700), (222, 37800), (223, 29500), (224, 7100), (226, 28400),
                    (241, 22700), (242, 43900), (243, 22600), (244, 32200), (246, 9200)]:
        expect('mrndc8', i, '[' + game['pro_item'][item].strip() + ']')
    for i in (190, 191, 440):
        expect('mrndc43', i, '500 крышек')
    for i in (192, 210, 442, 460):
        expect('mrndc43', i, '400 крышек')
    expect('rnddsrt', 102, 'радскорпионов')
    expect('bhrnddst', 300, 'армии Создателя')
    expect('bhrnddst', 508, 'Грабители')
    expect('bhrnddst', 509, 'Караван')


def check_common(sections, game, errors):
    """Составные сообщения и общие сюжеты в текстах Fallout 2 и мода."""
    def equal(file, i, value, context):
        if sections[file][i] != value:
            errors.append((file, i, context, sections[file][i], value))

    def joined(file, *parts):
        line = ''.join(sections[file][p] if isinstance(p, int) else p for p in parts).strip()
        for issue in problems(file, -1, '', line):
            errors.append((file, parts, issue, line))
        return line

    def test(file, expected, *parts):
        text = joined(file, *parts)
        if text != expected:
            errors.append((file, parts, 'составная фраза', text, expected))

    equal('generic', 21020, 'двадцать', 'нестандартный ID числительного')
    if 2020 in sections['generic']:
        errors.append(('generic', 2020, 'лишний номер для двадцати'))
    for i, j in [(106, 104), (122, 107), (123, 108), (124, 109), (112, 100)]:
        file = 'khansc2' if i == 106 else 'zimrholo' if i == 112 else 'dgi8'
        equal('obj_dude', i, sections[file][j], file)
    equal('ziradio', 51, sections['ncrc8'][106], 'передача сведений о патрулях')
    test('ziradio', 'Привет, меня зовут Саша. Хочу договориться об освобождении Джессики.',
         363, 'Саша', 364)
    for i in (360, 361):
        if 'Болт' not in sections['ziradio'][i]:
            errors.append(('ziradio', i, 'позывной из NCRC8 173'))
    # Вопрос о нескольких заложниках — ловушка. Только 371 говорит об одной.
    for i, word in [(370, 'заложниками'), (371, 'заложница одна'), (372, 'их'), (373, 'их')]:
        if word not in sections['ziradio'][i]:
            errors.append(('ziradio', i, 'проверка Болта', word))

    hero = sections['obj_dude']
    test('obj_dude', hero[277], 274, '1', 275)
    test('obj_dude', 'Вы восстановили 21 ед. здоровья.', 250, '21', 251)
    test('obj_dude', 'Вы обработали раны. Скорость восстановления увеличилась на 2 ед.',
         264, '2', 265)
    test('obj_dude', 'Псина не нуждается в лечении.', 'Псина', 289)
    # glhealit.int добавляет имя в именительном падеже и, при успехе, число.
    for i, (item, used) in enumerate([('Аптечка', 'аптечку'),
                                      ('Набор полевого медика', 'набор полевого медика'),
                                      ('Врачебная сумка', 'врачебную сумку'),
                                      ('Сумка фельдшера', 'сумку фельдшера')], 282):
        if game['pro_item'][(642 + i - 282) * 100].strip() != item or used not in hero[i]:
            errors.append(('obj_dude', i, 'медицинский предмет', item))
        for name in ('Кэссиди', 'Сулик', 'Валери'):
            prefix = hero[i].rstrip() + ' ' + name
            test('obj_dude', prefix + '. Восстановлено 5 ед. здоровья.', i, name, 286, '5', 287)
            test('obj_dude', prefix + '. Лечение не помогло.', i, name, 288)
    for i in (12400, 10600):
        item = game['pro_item'][i].strip()
        test('zimrvend', f'[Получено: {item}]', 154, item, 155)

    sulik = sections['kcsulik']
    for i, j in [(560, 704), (561, 705), (916, 1016), (917, 1017), (918, 1018),
                 (920, 1020), (921, 1021), (923, 1023)]:
        equal('kcsulik', i, sulik[j], f'повтор {j}')
    for i, n in [(122, 2), (125, 1), (128, 1)]:
        if sulik[i].count('$350') != n:
            errors.append(('kcsulik', i, 'долг Майде'))
    for i, cost in [(224, 800), (227, 650), (225, 1000), (229, 850), (234, 1500),
                    (237, 1350), (235, 3500), (239, 3100), (244, 750), (246, 650)]:
        if f'${cost}' not in sections['vcmainwk'][i]:
            errors.append(('vcmainwk', i, 'цена у Валери', cost))
    equal('vcmainwk', 358, '', 'служебное поле за комментарием')
    for i in (302, 350, 431, 432, 505):
        middle = ['Майами', 422, 'Майами'] if i == 505 else ['Майами']
        text = joined('ncstulit', i, *middle, 2505 if i == 505 else i + 1000)
        if i == 432 and '"Майами"' not in text:
            errors.append(('ncstulit', i, 'кавычки в прозвище', text))

    dice = 'zidcegrl'
    for i in (215, 219, 255, 258, 260, 261, 262, 263):
        text = joined(dice, i, 'Саша', i+2000)
        if not re.search(r' Саша[.,?]', text):
            errors.append((dice, i, 'обращение крупье', text))
    for i in range(320, 324):
        if 'Минимум 5 крышек' not in joined(dice, i, '5', 2321):
            errors.append((dice, i, 'минимальная ставка'))
    for n in ('5', '15', '25', '50', '100'):
        test(dice, f'Ставлю {n}.', 328, n, 2328)
        test(dice, f'[У вас {n}.]', 327, n, 2327)
    for i in (2352, 2353):
        joined(dice, 352, '5', i)
    for start, base in [(275, 250), (276, 260)]:
        for i in [*range(base, base+4), *range(300, 385)]:
            text = joined('zigengrv', start, i)
            if not text.startswith(sections['zigengrv'][start].rstrip() + ' '):
                errors.append(('zigengrv', start, i, 'осмотр могилы', text))
    for i in (510, 511, 520, 521, 530, 531):
        if not joined('zigengrv', 'Сулик', i).startswith('Сулик '):
            errors.append(('zigengrv', i, 'нет пробела после имени'))


def check_environment(game, errors):
    """Объекты с несколькими подписями. Проверяем и скрипт, и прототип."""
    for label, places in [
        ('Водяной насос', {'pro_scen': (17500, 90400, 235500)}),
        ('Диспетчерская вышка', {'pro_scen': (285400,), 'pro_tile': (334600,)}),
        ('Излучатель силового поля', {'scrname': (1910, 2303), 'pro_wall': (113500, 249600)}),
        ('Верхний этаж', {'pro_tile': (386000, 386100)}),
        ('Силовое поле', {'scrname': (340, 1911, 2302), 'pro_scen': (48900, 292900, 313800)}),
        ('Барная стойка', {'pro_wall': (46700,), 'pro_scen': (9400, 90000, 270600)}),
        ('Рельсы', {'pro_scen': (290700, 301700, 316200)}),
        ('Верёвка', {'pro_scen': (274100,)}),
        ('Дверной проём', {'pro_wall': (102200,)}),
        ('Зона выхода', {'scrname': (619,), 'pro_misc': (1600, 4600)}),
        ('Осветительный факел', {'pro_misc': (2400,), 'pro_item': (7900, 20500), 'proto': (321,)}),
        ('Плюшевый мишка', {'pro_misc': (5100,), 'pro_item': (60000,), 'proto': (320,)}),
        ('Плевок радтаракана', {'pro_misc': (5200,), 'pro_item': (72300,)}),
    ]:
        for name, ids in places.items():
            for i in ids:
                if game[name].get(i, '').strip() != normalize(label):
                    errors.append((name, i, 'название объекта', label))


def check_characters(game, sections, errors):
    """Сверяем имена из двух таблиц и привязку подписей к скриптам мода."""
    scripts = [line.partition(';')[0].strip().lower() for line in
               (MOD/'scripts/scripts.lst').read_text('latin1').splitlines()]
    source = (TEXT/'game/scrname.msg').read_text('latin1')
    annotated = [(int(i), script.lower()) for i, script in
                 re.findall(r'^\{(\d+)\}[^\r\n]*?#\s*([^\s;]+\.int)\b', source, re.I | re.M)]
    # В SCRNAME есть и пустые подписи. Без них сдвинется нумерация.
    if annotated != list(enumerate(scripts, 101)):
        errors.append(('scrname', 'сверить номера и комментарии с scripts.lst'))
    # В списке есть повторы, поэтому ключом служит номер, а не имя INT.
    original = {int(i): decode(text).strip() for i, _, text in
                MSG.findall((TEXT/'game/scrname.msg').read_bytes())}
    with (REPORT.parent / 'script_names.tsv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(['ID SCRNAME', 'Индекс в scripts.lst с нуля', 'Скрипт', 'Оригинал',
                         'В сборке', 'INT в mr', 'Одноимённый диалог в mr', '100', '101', '102'])
        for i, script in enumerate(scripts, 101):
            if i not in game['scrname']:
                errors.append(('scrname', i, 'нет записи для', script))
            key = script.removesuffix('.int')
            dialog = sections.get(key, {})
            writer.writerow([i, i-101, script, original.get(i, ''), game['scrname'].get(i, '').strip(),
                             'да' if (MOD/'scripts'/script).is_file() else 'нет',
                             key + '.msg' if key in sections else '',
                             *(' '.join(dialog.get(n, '').splitlines()) for n in (100, 101, 102))])

    def expect(name, i, expected):
        if game[name].get(i, '').strip() != normalize(expected):
            errors.append((name, i, 'проверить подпись', expected))

    for label, crit, script in [
        ('Вик', 6200, 150), ('Сулик', 9700, 483), ('Мальчик', 16500, 205),
        ('Отец Малкин', 15200, 1533), ('Док Камден', 16000, 1595),
        ('Корооль Крыыс', 30900, 929), ('НИК-9', 36800, 1079),
        ('Стюарт Литтл', 43400, 544), ('Дэниел Фэн', 49300, 1410),
        ('Вал', 56300, 1560), ('Брат Джейсон', 57400, 1579),
        ('Трог', 59600, 1686), ('Уитмор', 62400, 1831), ('Анна', 69900, 1863),
        ('Говард Кэбот', 75800, 1578), ('Кэндис', 76000, 1569),
        ('Карджун', 93600, 1964), ('Пако Гальярдо', 98000, 2514),
    ]:
        expect('pro_crit', crit, label)
        expect('scrname', script, label)
    for name, first, levels in [('Горис', 319, 6), ('Майрон', 325, 4), ('Кэссиди', 338, 4),
                                ('Псина', 343, 6), ('Док Камден', 583, 6)]:
        for n in range(levels):
            expect('pro_crit', 100 * (first + n), f'{name}, уровень {n+1}')
    for i, label in [(322, 'Смок'), (840, 'Дым'), (426, 'Болельщик'), (1615, 'Вентилятор'),
                     (200, 'Фаррел'), (941, 'Холден'), (1072, 'Валери'),
                     (1448, 'Дэниел Фэн'), (1463, 'Дэниел Фэн'), (1838, 'Каменный столп'),
                     (2223, 'Колодец'), (2224, 'Верёвка')]:
        expect('scrname', i, label)

    # Заголовок MAP хранит номер скрипта, увеличенный на единицу.
    for map_name, i, label in [
        ('KHAexcav', 1660, 'Карта раскопок'), ('KHAarena', 1662, 'Карта арены'),
        ('NCRdarwi', 1824, 'Ранчо Дарвина'), ('NCRvault', 1650, 'Убежище 15'),
        ('CEDcaves', 1953, 'Радиоактивные пещеры Сидар-Сити'),
    ]:
        with (MOD/'maps'/(map_name + '.map')).open('rb') as stream:
            header = stream.read(40)
        if int.from_bytes(header[36:40], 'big') + 100 != i:
            errors.append(('scrname', i, 'изменилась привязка карты', map_name))
        expect('scrname', i, label)


def main():
    reviewed = json.loads((ROOT / 'ru/reviewed.json').read_text('utf8'))
    reviewed_game = json.loads((ROOT / 'ru/reviewed_game.json').read_text('utf8'))
    errors = []
    report = []
    sections = {}
    game = {}
    files = [('dialog', f) for f in sorted(reviewed)] + [('game', f) for f in sorted(reviewed_game)]
    packed = {p.rsplit('/', 1)[-1]: data for archive in ('ce.dat', 'f2_res.dat')
              for p, data in dat(MR/archive) if p.endswith('.msg')}
    for folder, filename in files:
        name = filename.lower().removesuffix('.msg')
        if folder == 'dialog':
            sections[name] = fields(OUT/folder/filename)
        else:
            game[name] = fields(OUT/folder/filename)
        sizes = {}
        start = len(errors)
        repeated = {}
        # У повторных ID считаем оба вхождения, включая вариант с #.
        source_bytes = packed.get(filename.lower()) if folder == 'game' else None
        original = MSG.findall(source_bytes if source_bytes is not None else (TEXT/folder/filename).read_bytes())
        translated = MSG.findall((OUT/folder/filename).read_bytes())
        for (key, voice, raw), (new_key, new_voice, body) in zip(original, translated, strict=True):
            if (key, voice) != (new_key, new_voice):
                raise ValueError(f'{filename}: изменились ID или метка озвучки {key!r}')
            i = int(key)
            source = decode(raw).strip()
            if not source:
                continue
            ru = body.decode('cp1251')
            sizes[i] = max(sizes.get(i, 0), len(body))
            if name == 'pipboy' and i >= 1000:
                # Кавычки и выделение могут продолжаться на следующей строке.
                # Разделители **END-...** сверяются с оригиналом в verify.py.
                continue
            for why in problems(name, i, source, ru):
                errors.append((filename, i, why, ru))
            if name in ('pro_scen', 'pro_wall', 'pro_tile', 'pro_misc'):
                if i % 100 == 1 and repeated.setdefault(source, ru.strip()) != ru.strip():
                    errors.append((filename, i, 'разные переводы одного описания', ru))
                if i % 100 == 0 and ru.strip().endswith(('.', ',')):
                    errors.append((filename, i, 'пунктуация в названии', ru))
            # Подписи рисунков повторяются во всех подменю памятника.
            if name == 'elkoi17' and source.startswith("'"):
                if repeated.setdefault(source, ru.strip()) != ru.strip():
                    errors.append((filename, i, 'разные подписи одного рисунка', ru))
        if name == 'pipboy':
            for group in paragraphs():
                first = group[0][0]
                src = ' '.join(s for _, s in group)
                para = ' '.join(game[name][n].strip() for n, _ in group)
                for why in problems(name, first, src, para):
                    errors.append((filename, first, why, para))
            for i, t in keyed(ROOT/'ru/letters.txt').items():
                if normalize(t) != game[name].get(i):
                    errors.append((filename, i, 'строка голодиска после сборки отличается от правки'))
        longest = max(sizes, key=sizes.get)
        report.append([filename, sum(bool(x.strip()) for _, _, x in original),
                       longest, sizes[longest], len(errors)-start])
    # Сбои выбора словарной строки или импорта Fallout 2 не должны вытеснять
    # точечные правки инвентаря, журнала, объектов и персонажей.
    for name in sorted(set(game) | {'quests', 'pro_crit', 'pro_item', 'proto', 'scrname', 'misc', 'editor'}):
        if name not in game:
            game[name] = fields(OUT/'game'/(name+'.msg'))
        for i, t in keyed(ROOT/'ru/edits/game'/(name+'.txt')).items():
            if game[name].get(i, '').strip() != normalize(t):
                errors.append((name, i, 'текст после сборки отличается от правки'))
    check_environment(game, errors)
    REPORT.parent.mkdir(exist_ok=True)
    check_characters(game, sections, errors)
    if 'pro_item.msg' in reviewed_game:
        check_items(game, errors)
    if 'vltc2' in sections:
        v = sections['vltc2']
        for i in range(6000, 6005):
            if v[i]+v[5999] != v[i].strip()+' теперь в порядке.':
                errors.append(('vltc2', i, 'результат лечения', v[i]+v[5999]))
        if {v[6002], game['scrname'][1195], game['pro_crit'][34200]} != {'Псина'}:
            errors.append(('vltc2', 6002, 'имя спутника'))
    if 'elkoc6' in sections:
        items = game['pro_item']
        if items[53401] != items[54601] or items[53400] == items[54600]:
            errors.append(('pro_item', 53400, 'различать протоколы только по заголовку'))
    if 'shfc1' in sections:
        luigi, ishmael = sections['shfc1'], sections['shfc2']
        for i, j in [(103, 104), (105, 103), (107, 107)]:
            if luigi[i] != ishmael[j]:
                errors.append(('shfc1', i, 'разные итоги события', 'shfc2', j))
        if not (luigi[930].endswith(' "') and luigi[931].startswith('",')):
            errors.append(('shfc1', 930, 'кавычки вокруг имени'))
        for i, j in [(162, 127), (200, 129), (201, 126), (203, 128)]:
            if ishmael[i].strip('".! ') not in sections['shfi1'][j]:
                errors.append(('shfc2', i, 'проповедь отличается от записи', 'shfi1', j))
        if sections['shfi1'][110] != sections['shfi2'][110]:
            errors.append(('shfi2', 110, 'расхождение при отключении проповеди'))
    if 'dgc20' in sections:
        dog = sections['dgc20']
        for i in (109, 116, 129, 133, 154):
            if game['pro_crit'][34200] not in dog[i]:
                errors.append(('dgc20', i, 'кличка Псина'))
        for i in range(145, 155):
            if not re.fullmatch(r'Перед вами [А-Я][а-я]+\.', dog[155] + dog[i]):
                errors.append(('dgc20', i, 'осмотр собаки', dog[155] + dog[i]))
        for title, i, j, amounts in [('dgc9', 451, 452, (20, 50)),
                                     ('dgc13', 269, 2690, (200, 300, 400, 600))]:
            section = sections[title]
            for value in amounts:
                text = section[i] + str(value) + section[j]
                expected = f' {value} крышек'
                if (expected not in text or list(problems(title, -1, '', text))
                        or (title == 'dgc9' and '[Заплатить' + expected + ']' not in text)):
                    errors.append((title, i, 'подстановка цены', text))
        graves = sections['dgi20']
        for i in range(101, 109):
            if not re.search(r': [А-Я]', graves[109] + graves[i]):
                errors.append(('dgi20', i, 'надпись на надгробии'))
        if sections['dgi8'][108] != sections['dgi9'][109]:
            errors.append(('dgi8', 108, 'сопоставление пуль', 'dgi9', 109))
        letter = sections['dgi13']
        if 'посыльного' not in letter[100] or letter[100].replace('посыльного', 'посыльную') != letter[101]:
            errors.append(('dgi13', 100, 'мужской и женский варианты письма'))
    if 'wendc30' in sections:
        check_wendover(sections, game, errors)
    if 'ncrc20' in sections:
        check_ncr(sections, game, errors)
    if 'lvc1' in sections:
        check_vegas(sections, game, errors)
    if 'khansc2' in sections:
        check_khans(sections, game, errors)
    if 'v22c14' in sections:
        check_v22(sections, game, errors)
    if 'groomc8' in sections:
        check_groom(sections, game, errors)
    if 'sandsc3' in sections:
        check_sands(sections, game, errors)
    if 'cedc1' in sections:
        check_cedar(sections, game, errors)
    if 'skrapm1' in sections:
        check_skrap(sections, game, errors)
    if 'morc3' in sections:
        check_morrow(sections, game, errors)
    if 'ziwepcmp' in sections:
        check_special(sections, game, errors)
    if 'mrndc27' in sections:
        check_encounters(sections, game, errors)
    if 'obj_dude' in sections:
        check_common(sections, game, errors)
    with REPORT.open('w', encoding='utf-8-sig', newline='') as stream:
        w = csv.writer(stream, delimiter='\t')
        w.writerow(['Файл', 'Непустых записей', 'ID самой длинной', 'Байт CP1251', 'Замечаний по тексту'])
        w.writerows(report)
    for row in errors:
        print(*row)
    print(f'Файлов {len(report)}, записей {sum(row[1] for row in report)}, '
          f'максимальная длина {max(row[3] for row in report)} байт. Всего замечаний {len(errors)}.')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
