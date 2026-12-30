"""Показать реплики с именем героя. Запуск из корня

    python -X utf8 tools/check_names.py

Читаем INT как данные. Поддержаны прямые последовательности message_str
и obj_name(dude_obj) с конкатенацией, включая имя в начале и повторы имени.
Сравнения имени со строковой константой учитываем отдельно от реплик.
Ветви не исполняются. Косвенные обращения через переменные и общие скрипты
не восстанавливаются. Пунктуация проверяется по типовым конструкциям.
Смысл и падежи проверяются при чтении reports/names.tsv.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter

from resources import FALLOUT, MOD, MSG, ROOT, TEXT, dat, decode, keyed, normalize

SCRIPTS = MOD / 'scripts'
REPORT = ROOT / 'reports/names.tsv'
MORROW_MISSING = {'mori1.int': 1773, 'mori2.int': 1778, 'mori3.int': 1779}
BASE_SCRIPTS = {'kcsulik.int': 383, 'ncstulit.int': 444, 'vcmainwk.int': 972,
                'zcbrahmn.int': 203, 'zigengrv.int': 69}
NAME = 'Саша'  # Подходит для обеих веток пола героя.
VARIANT_KEYS = {(stem + '.msg', i, source) for stem, i, source, _ in
             json.loads((ROOT / 'ru/variants.json').read_text('utf8'))}
# В этих фразах имя служит подлежащим или составляет весь ответ.
# Ограничиваем проверку конкретными стыками в конкретном файле.
# Ключ — имя файла и номер поля после подстановки, значения — края фразы.
SUBJECT = {
    ('zidcegrl', 2344): ('! ', ' еще одну штуку'),
    ('ncstulit', 422): ('.) ', '... '),
    ('ncstulit', 1490): (', ', ' Ураган, '),
    ('ncstulit', 2490): (' Ураган, ', ' Драчун.'),
    ('morc8', 452): ('', ' помнит, как мутя бум-бум Элко!'),
    ('cedc1', 202): ('Я ', ' и хочу вступить в Братство.'),
    ('cedc20', 494): ('', ' думать не умеет.'),
    ('cedc43', 207): ('Рыцарь ', ' у ворот!'),
    ('groomc7', 202): ('Я ', ' и вроде бы имею право на скидку.'),
    ('groomc7', 206): ('Я ', ' и хочу кое-что купить. Хватит болтать, показывай товар.'),
    ('v22c14', 245): ('Теперь и ', ' тут.'),
    ('khansc2', 322): ('Думаешь, ', ' еще в пеленках?'),
    ('khansc2', 452): ('Теперь ', ' в Убежище навсегда?'),
    ('khansc2', 908): ('помогли, и ', ' снова наверху!'),
    ('khansc2', 1282): ('', ' убьет! '),
    ('khansc2', 1283): (' убьет! ', ' радуется!'),
    ('khansc5', 245): ('Щас ', ' ногой топнет!'),
    ('khansc8', 303): (' говорит ', '! Пока-пока!'),
    ('khansc12', 262): ('Меня зовут ', '. '),
    ('khansc15', 344): ('Ха-ха-ха! ', ' всех сильнее!'),
    ('khansc23', 272): (' говорит ', '. Моя пора.'),
    ('khansc25', 374): (' получит ', '?'),
    ('khansc25', 383): (' просит ', '.'),
    ('khansc25', 392): ('Хочешь, ', ' портфель найдет?'),
    ('khansc33', 347): ('Так говорит ', '!'),
    ('khansc35', 251): ('Агент ', ' из секретной службы'),
    ('khansc41', 554): ('с врагами ', '. Как и положено'),
    ('khansi14', 206): ('На связи ', '. Как слышно?'),
    **{('khansi14', n): ('. ', ' заканчивает передачу!') for n in (226, 232, 261, 304)},
    ('lvc7', 642): ('', ' крушить!'),
    ('lvc48', 211): ('Ты ', ' из Элко.'),
    ('lvc48', 641): ('должно быть, ', ' из Элко.'),
    ('dgc1', 404): (' возьмет ', '?'),
    ('dgc5', 1444): (' просит ', '.'),
    ('dgc12', 554): (' поверит ', '!'),
    ('dgc13', 251): (' нравится ', '?'),
    ('dgc14', 318): (' получит ', '?'),
    ('dgc22', 1894): (' дает ', '!'),
    ('dgc22', 1928): ('', ' их '),
    ('dgc23', 1196): (' что ', ' ничего не '),
    ('dgc23', 1203): (' Террасы ', ' грустит.'),
    ('dgc25', 324): (' видит ', '?!'),
    ('dgc35', 792): ('! ', ' сперва!'),
    ('dgc35', 1032): ('? ', ' не боится!'),
    ('wendc1', 307): ('Пусть ', ' у маленького '),
    ('wendc2', 2182): (' сделать ', '?'),
    ('wendc2', 2225): (' него ', ' в беду '),
    ('wendc2', 2233): (' потом ', ' в беду '),
    ('wendc2', 2252): (' заметит ', '?'),
    ('wendc4', 741): ('', ''),
    ('wendc6', 857): ('', ' уходит.'),
    ('wendc9', 583): (' как ', ' говорит?'),
    ('wendc9', 585): (' говорит ', ', а то '),
    ('wendc9', 603): (' что ', ' смешно говорит.'),
    ('wendc9', 654): (' уходит ', ' [Уйти]'),
    ('wendc9', 743): (' краше ', '?'),
    ('wendc11', 764): ('', ' идет на ПОДВИГ'),
    ('wendc16', 395): (' тебе ', '!'),
    ('wendc18', 1004): ('', ' хочет блестяшки '),
    ('wendc18', 1014): ('', ' хочет блестяшки '),
    ('wendc28', 1263): ('', ' задаст '),
    ('wendc28', 1294): (' Больше ', ' не придет!'),
    ('wendc28', 1353): ('. ', ' идет.'),
    ('wendc28', 1364): ('. ', ' плохо себя ведет.'),
    ('wendc28', 1373): ('. ', ' хорошо работает.'),
    ('wendc32', 322): ('', ' уходит.'),
    ('wendc41', 312): ('! ', ' точно попадет '),
    ('wendc46', 1102): ('попробует. ', ' тебя благодарит.'),
}
PUSH = bytes.fromhex('c0 01')
PLAYER = bytes.fromhex('80 bf 80 a4')  # dude_obj, obj_name
ADD = bytes.fromhex('80 39')
MESSAGE = bytes.fromhex('81 05')
# В DGC33 и DGC36 имя также сравнивают с Nemo и Jonas в разных регистрах.
# После obj_name следует строковая константа (смещение в таблице INT) и ==.
NAME_TEST = re.compile(PLAYER + b'\x90\x01.{4}\x80\x33', re.S)


def integer(n):
    return PUSH + n.to_bytes(4, 'big')


def numeric_prefix(data, script_id):
    """В WENDC30 и LVC36 перед именем стоит число без message_str.

    Не выдавать предполагаемую фразу за результат выполнения скрипта.
    Исключение ограничено этой последовательностью до вызова giq_option.
    """
    if script_id not in (1495, 2485):
        return set()
    number, node = (3031, 192) if script_id == 1495 else (211, 44)
    before = integer(script_id) + integer(number)
    pattern = (before + PLAYER + ADD + integer(script_id) + integer(number+1)
               + MESSAGE + ADD + integer(node) + integer(50) + bytes.fromhex('81 21'))
    return {m.start() + len(before) for m in re.finditer(re.escape(pattern), data)}


def fixed_suffix(data, script_id):
    """В одной ветке Рамзес добавляет к имени строку из INT. Вызов MSG 302 проверяется отдельно."""
    if script_id != 2288 or b", let's search the place." not in data:
        return set()
    pattern = PLAYER + bytes.fromhex('90 01 00 00 00 06') + ADD + integer(8) + bytes.fromhex('81 0a')
    return {m.start() for m in re.finditer(re.escape(pattern), data)}


def output_kind(code):
    """Что получает результат сложения в INT этой версии мода."""
    if code.startswith(bytes.fromhex('81 1e')):
        return 'реплика'
    if code.startswith(PUSH) and code[6:8] == bytes.fromhex('81 20'):
        return 'реплика'  # gsay_message с реакцией, например V22C14 770
    if code.startswith(PUSH) and code[6:8] == bytes.fromhex('81 0a'):
        return 'надпись'
    # giq_option и gsay_option. Второй строит ответ Элайасу в KHANSC12.
    if code.startswith(PUSH) and code[6:8] == PUSH and code[12:14] in (
            bytes.fromhex('81 21'), bytes.fromhex('81 1f')):
        return 'ответ'
    return None


def expressions(data, script_id, *, captured=None):
    """В scripts.lst первая строка соответствует номеру диалога 1.

    INT хранит операнды в обратной польской записи. Например, выражение
    MSG(710) NAME + MSG(711) + NAME + MSG(712) + дает одну реплику.
    Для варианта NAME MSG(311) + первого вызова MSG нет.
    """
    msg = re.escape(integer(script_id) + PUSH) + b'(.{4})' + MESSAGE
    step = PLAYER + ADD + msg + ADD
    # Начальное имя, как и обычную реплику, можно продолжить еще одной вставкой.
    initial = b'(?:' + msg + step + b'|' + PLAYER + msg + ADD + b')'
    if script_id == 444:
        # Стюарт, Node023. Ремарка 420 и обращение 421 стоят перед именем.
        initial = b'(?:' + msg + msg + ADD + step + b'|' + initial + b')'
    # У Оррелла ответ 391 заканчивается на имени. В INT нет обращения
    # к пустому полю 392, поэтому в отчёте оставляем только 391+имя.
    # Часовой в CEDC38 и CEDC38A также заканчивает надпись именем,
    # без MSG 184, хотя в оригинале есть продолжение фразы.
    final_name = {1692: 391, 1454: 183}
    if script_id in final_name:
        prefix = integer(script_id) + integer(final_name[script_id]) + MESSAGE + PLAYER + ADD
        initial = b'(?:' + initial + b'|' + re.escape(prefix) + b')'
    # Чачик добавляет к MSG(208) + NAME + MSG(209) еще один MSG без NAME.
    expression = re.compile(initial + b'(?:' + step + b'|' + msg + ADD + b')*', re.S)
    token = re.compile(msg + b'|' + PLAYER, re.S)
    seen = set()
    for match in expression.finditer(data):
        kind = output_kind(data[match.end():match.end() + 14])
        if (script_id == 444 and data.startswith(integer(22) + bytes.fromhex('80 13'), match.end())
                and match.group().startswith(integer(444) + integer(490))):
            kind = 'текст в переменной 22'
        # У жителей и пленниц дополнительный message_str перед float_msg.
        # Проверяем саму склейку. Как с ней поступит движок, здесь не видно.
        if (script_id in (1557, 1827)
                and match.group() == integer(script_id) + integer(310) + MESSAGE
                + PLAYER + ADD + integer(script_id) + integer(311) + MESSAGE + ADD
                and data.startswith(MESSAGE + integer(8) + bytes.fromhex('81 0a'), match.end())):
            kind = 'надпись (повторный message_str)'
        if not kind:
            continue
        parts = []
        for item in token.finditer(data, match.start(), match.end()):
            if item[1] is None:
                parts.append(None)
                seen.add(item.start())
            else:
                parts.append(int.from_bytes(item[1], 'big'))
        yield match.start(), kind, parts
    # В рации проверяем все три таблицы вместе.
    if captured is not None:
        captured.update(seen)
        return
    # Две группы выкриков передают имя аргументом floater_rand_with_check_cust.
    if script_id == 410:
        helper = PLAYER + integer(3) + integer(30) + bytes.fromhex('80 05 80 1a')
        helper_calls = [m.start() for m in re.finditer(re.escape(helper), data)]
        if len(helper_calls) != 2:
            raise ValueError('ZIDCEGRL: изменились вызовы выбора надписи')
        seen.update(helper_calls)
        for i in (215, 219):
            yield helper_calls[1], 'надпись по диапазону', [i, None, i+2000]
    # Не пропускаем молча новые варианты вызова obj_name(dude_obj).
    tests = {m.start() for m in NAME_TEST.finditer(data)}
    missing = ({m.start() for m in re.finditer(PLAYER, data)} - seen - tests
               - numeric_prefix(data, script_id) - fixed_suffix(data, script_id))
    if missing:
        raise ValueError(f'scripts.lst {script_id}, не разобраны смещения INT {sorted(missing)}')


def messages(filename, digest):
    source = (TEXT / 'dialog' / filename).read_bytes()
    if hashlib.sha256(source).hexdigest() != digest:
        raise ValueError(f'{filename} отличается от ru/reviewed.json')
    edits = keyed(ROOT / 'ru/edits/dialog' / (filename.lower().removesuffix('.msg') + '.txt'))
    result = {None: NAME}
    for match in MSG.finditer(source):
        key, _, raw = match.groups()
        i = int(key)
        # У MRNDC19 вторая 262 не закомментирована. Только в этой редакции
        # и только при наличии первой 262 исключаем её из словаря по ID.
        if ((filename.lower(), i, decode(raw.strip())) in VARIANT_KEYS
                and (source[match.start()-1:match.start()] == b'#'
                     or (filename.lower() == 'mrndc19.msg' and i == 262 and i in result))):
            continue
        if i in result:
            raise ValueError(f'{filename} повтор ID {i}')
        if not raw.strip():
            result[i] = decode(raw)
            continue
        body = normalize(edits[i])
        if not body or body.strip() != body:
            raise ValueError(f'{filename} {i}, проверьте границы текста в правках')
        # То же правило краевых пробелов, что и в build.replace_field.
        left = raw[:len(raw) - len(raw.lstrip())]
        right = raw[len(raw.rstrip()):]
        result[i] = (left + body.encode('cp1251') + right).decode('cp1251')
    return result


def check(parts, fields, name=''):
    line = ''.join(fields[i] for i in parts)
    size = len(line.encode('cp1251'))
    issues = []
    for index, key in enumerate(parts):
        if key is not None:
            continue
        if index == len(parts) - 1:
            ending = {'sandsc6': (391, 'меня зовут '), 'cedc38': (183, 'Паладин ')}.get(name)
            if not ending or parts != [ending[0], None] or not fields[ending[0]].endswith(ending[1]):
                issues.append('проверить имя в конце реплики')
            continue
        after = fields[parts[index + 1]]
        if name == 'ncstulit' and parts[index + 1] == 1322:
            if fields[parts[index - 1]] not in ('Моя ', 'МОЯ ') or not after.startswith(' НЕ '):
                issues.append('проверить ответ Стюарту')
            continue
        # После третьего имени стоит пунктуация 3422 и отдельный вопрос 423.
        if name == 'ncstulit' and parts[index+1:] == [3422, 423]:
            after += fields[423]
        subject = SUBJECT.get((name, parts[index + 1]))
        if subject:
            left, right = subject
            before = fields[parts[index - 1]] if index else ''
            # У Датча пустой хвост 741, у Вал пустое начало 856.
            if (bool(before) != bool(left) or not before.endswith(left)
                    or (not right and after)
                    or not after.startswith(right)):
                issues.append('проверить имя в роли подлежащего')
            continue
        # У Тины и в меню входа на терминал Сидар-Сити имя идёт после пустого поля.
        empty_start = (name == 'khansc13' and parts == [610, None, 611]
                       or name == 'cedi1' and len(parts) == 3 and index == 1
                       and parts[0] in (201, 203, 205, 631, 633, 635, 701, 703, 705, 881, 883, 885)
                       and parts[2] == parts[0] + 1)
        if index and not (empty_start and fields[parts[0]] == ''):
            before = fields[parts[index - 1]]
            # В SHFC1 930/931 кавычки вокруг имени находятся в разных полях.
            if before.endswith('"') and after.startswith('"'):
                before, after = before[:-1], after[1:]
            if not re.search(r'\S \Z', before):
                issues.append('пробел перед именем')
            # При знакомстве имя может быть частью сказуемого.
            elif (before[-2] not in ',.!?]'
                  and not (name in ('cedc2', 'cedi1') and before.lower().endswith('паладин '))
                  and not re.search(
                    r'\b(?:зовут(?: меня)?|зовите меня|звать(?: меня)?|ты ведь|моя ж[е]?|(?:имя|моя|я|это)(?: -)?) \Z', before, re.I)):
                issues.append('проверить обращение перед именем')
        # У Сандерса и Кит сразу за именем может идти действие игрока.
        if not re.match(r'(?:[.,!?:;]+(?:\Z| \S)| - \S| \[\S[^\[\]]*\])', after):
            issues.append('знак или пробел после имени')
    if line.count('"') % 2 or line.count('*') % 2 or line.count('[') != line.count(']'):
        issues.append('парные знаки')
    if size >= 1024:
        issues.append('длина')
    return size, ', '.join(issues), line


def base_scripts():
    """В базовых архивах ищем только конкретные INT, отсутствующие в mr."""
    names = {'scripts/' + filename for filename in BASE_SCRIPTS}
    result = {}
    for archive in ('master.dat', 'PATCH000.DAT'):
        path = FALLOUT / archive
        if path.is_file():
            result.update((filename.split('/')[1], data) for filename, data in dat(path, only=names))
    return result


def radio_names(data, ids):
    seen = set()
    uses = {}
    for script, expected, count in [('vltc2.int', 1348, 14), ('khansi14.int', 1760, 11),
                                    ('ziradio.int', 1770, 2)]:
        uses[script] = list(expressions(data, ids[script], captured=seen))
        if ids[script] != expected or len(uses[script]) != count:
            raise ValueError(f'ZIRADIO: изменились обращения к {script}')
    if seen != {m.start() for m in re.finditer(PLAYER, data)}:
        raise ValueError('ZIRADIO: не все вставки имени учтены')
    return uses


def inspect_dialogs(reviewed):
    """Собрать строки в памяти. Запись отчета выполняется отдельно."""
    ids = {row.partition(';')[0].strip().lower(): i for i, row in enumerate(
        (SCRIPTS / 'scripts.lst').read_text('latin1').splitlines(), 1)}
    files = {path.name.lower(): path for path in SCRIPTS.iterdir()}
    base = base_scripts()
    radio = radio_names(files['ziradio.int'].read_bytes(), ids) if 'ziradio.msg' in {
        f.lower() for f in reviewed} else {}
    rows = []
    counts = Counter()
    tests = Counter()
    skipped = []
    for filename, digest in sorted(reviewed.items()):
        script = filename.lower().removesuffix('.msg') + '.int'
        fields = messages(filename, digest)
        if script not in files and (script, ids.get(script)) in {
                ('generic.int', 14), ('genmaria.int', None), *BASE_SCRIPTS.items()} and script not in base:
            skipped.append(filename)
            continue
        # В каталоге мода нет INT. BHRNDDST.INT находится в master.dat,
        # а у MRNDC27 осталась только регистрация. Оба номера сохранены.
        if script not in files and (script, ids.get(script)) in {
                ('bhrnddst.int', 680), ('mrndc27.int', 1943)}:
            skipped.append(filename)
            continue
        if (script in {f'mrndc{n}.int' for n in (7, 8, 19, 26, 30, 31, 34, 45, 53)}
                and script not in files and script not in ids):
            skipped.append(filename)
            continue
        # У старых пультов и двери Морроу есть номера, но нет своих INT.
        if (script in MORROW_MISSING and script not in files
                and ids.get(script) == MORROW_MISSING[script]):
            skipped.append(filename)
            continue
        # У форта нет записей в scripts.lst. Собственный INT сохранился
        # только у пещер. Пометки CEDC10 и MORI3 в SKRAPM1 не задают ID.
        if (re.fullmatch(r'skrap(?:c(?:[1-9]|1[0-2])|m1)\.int', script)
                and script not in files and script not in ids):
            skipped.append(filename)
            continue
        # У вариантов разговора Джонни у колодца, прачки норманов, мародеров
        # и пастухов Диаса нет собственных INT и записей в scripts.lst. В частности,
        # содержимое Unn отличается от NCRC19. Не брать чужие смещения.
        if (script in ('dgc35 xxxxx.int', 'mrndc49.int', 'unn.int', 'mrndc47.int',
                       'groomc17.int', 'groomc42.int', 'groomc47.int',
                       'groomc48.int', 'groomc53.int', 'cedc70a.int', 'mrndc29.int', 'mrndc9.int')
                and script not in files and script not in ids):
            skipped.append(filename)
            continue
        if (script in ('vegasm6.int', 'skrapm2.int') and script in files and script not in ids
                and PLAYER not in files[script].read_bytes()):
            print(f'{filename}: INT без записи в scripts.lst, прямых вставок имени нет.')
            continue
        if (script not in files and script not in base) or script not in ids:
            raise ValueError(f'{filename}: нет {script} или записи в scripts.lst')
        data = files[script].read_bytes() if script in files else base[script]
        if script not in files and ids[script] != BASE_SCRIPTS[script]:
            raise ValueError(f'{filename}: изменился номер скрипта базовой игры')
        for offset in sorted(numeric_prefix(data, ids[script])):
            number = 3031 if ids[script] == 1495 else 211
            print(f'{filename} {offset:#x}: в оригинале перед именем число {number} без message_str. '
                  'В отчет прямых текстовых подстановок не включено.')
        for offset in sorted(fixed_suffix(data, ids[script])):
            print(f'{filename} {offset:#x}: после имени строка из INT, вне пакета MSG.')
        tests[filename] = len(NAME_TEST.findall(data))
        if script == 'lvi64.int' and ids[script] == 2499 and ids.get('zislots.int') == 377:
            external = [parts for _, _, parts in expressions(data, 377)]
            if external != [[2101, None, 2102], [2103, None, 2104], [2131, None, 2132]]:
                raise ValueError(f'{filename}: изменились ссылки на ziSlots')
            print(f'{filename}: три вставки имени обращаются к ziSlots (377), вне LVI64.MSG.')
            continue
        # Житель берет благодарность из V22M2, караульный — ответ из V22C18.
        # В отчете указываем MSG, а рядом с типом вызова — имя вызывающего INT.
        other = {'v22m2.int': ('v22c4.int', 310), 'v22c18.int': ('v22c7.int', 438)}
        uses = [] if script in ('v22c4.int', 'ziradio.int') else list(expressions(data, ids[script]))
        if script in radio:
            uses.extend((pos, kind + ' (ZIRADIO.INT)', parts) for pos, kind, parts in radio[script])
        if script not in files:
            uses = [(pos, kind + ' (Fallout 2)', parts) for pos, kind, parts in uses]
        if script in other:
            caller, start = other[script]
            extra = list(expressions(files[caller].read_bytes(), ids[script]))
            if [parts for _, _, parts in extra] != [[start, None, start+1]]:
                raise ValueError(f'{filename}: изменились ссылки из {caller}')
            uses.extend((pos, kind + f' ({caller.upper()})', parts) for pos, kind, parts in extra)
        # Дополнительные посты и терминалы не имеют собственных MSG.
        # Сверяем именно те таблицы и номера, которые вызывают их INT.
        shared = {
            'cedc38.int': {'cedc38a.int': [[183, None]]},
            'cedc43.int': {'cedc43b.int': [[206, None, 207]]},
            'cedi1.int': {
                'cedi1b.int': [[i, None, i+1] for i in (631, 633, 635)],
                'cedi1c.int': [[i, None, i+1] for i in (701, 703, 705, 710)],
                'cedi1d.int': [[i, None, i+1] for i in (881, 883, 885)],
                'cedi1e.int': [[1025, None, 1026]],
            },
        }
        for caller, expected in shared.get(script, {}).items():
            extra = list(expressions(files[caller].read_bytes(), ids[script]))
            if [parts for _, _, parts in extra] != expected:
                raise ValueError(f'{filename}: изменились ссылки из {caller}')
            uses.extend((pos, kind + f' ({caller.upper()})', parts) for pos, kind, parts in extra)
        for offset, kind, parts in uses:
            size, issues, line = check(parts, fields, filename.lower().removesuffix('.msg'))
            layout = '+'.join(str(i) if i is not None else 'имя' for i in parts)
            rows.append([filename, hex(offset), kind, layout, size, issues, line])
            counts[filename] += parts.count(None)
    return rows, counts, tests, skipped


def main():
    reviewed = json.loads((ROOT / 'ru/reviewed.json').read_text('utf8'))
    rows, counts, tests, skipped = inspect_dialogs(reviewed)
    REPORT.parent.mkdir(exist_ok=True)
    with REPORT.open('w', encoding='utf-8-sig', newline='') as stream:
        out = csv.writer(stream, delimiter='\t')
        out.writerow(['Файл', 'Смещение INT', 'Вид', 'ID и имя', 'Байт CP1251', 'Замечания', 'Реплика'])
        out.writerows(rows)
    problems = sum(bool(row[5]) for row in rows)
    if skipped:
        print('Без доступного INT для этой проверки:', ', '.join(skipped))
    for filename, count in tests.items():
        if count:
            print(f'{filename}: сравнений имени с константой {count}, в подстановки не входят.')
    print(f'Проверено INT {len(reviewed) - len(skipped)}, с именем {len(counts)}, реплик {len(rows)}, '
          f'подстановок {sum(counts.values())}, замечаний {problems}.')
    return int(bool(problems))


if __name__ == '__main__':
    sys.exit(main())
