"""Построить сводку по отчётам последней сборки."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from resources import ROOT, MOD


REPORTS = ROOT / 'reports'
# Группировка для вычитки. У общего диалога только один основной этап.
# Сначала разбираем встречи при локациях, затем все остальные MRND*.
DIALOG = {
    'Элко, убежище и руины': 'elko* pelk* vlt*',
    'Шаффлстоп': 'shf* mrndc2',
    'Дейглоу': 'dg* mrndc3 mrndc4 mrndc22',
    'Уэндовер': 'wend* mrndc21 mrndc49',
    'НКР-15 и Убежище 15': 'ncr* vault15 unn mrndc17 mrndc47 mrndc56',
    'Лас-Вегас': 'lv* vegasm6 mrndc35 mrndc36',
    'Ханы': 'khans* mrndc1 mrndc6 mrndc58',
    'Убежище 22': 'v22*',
    'Грум-Лейк и Зона 51': 'groom* mrndc52 mrndc59',
    'База «Красные пески»': 'sands* rsemit1a mrndc11 mrndc28 mrndc54 mrndc55',
    'Сидар-Сити': 'ced* mrndc61',
    'Форт Скрап и пещеры': 'skrap*',
    'Комплекс Морроу': 'mor* mi1 mrndc29',
    'Особые локации и стрельбище': (
        'apes* cafe* doppc1 farm* mrndc9 fool* plant* pitboss1 pitchase '
        'zmfirang zctarget zitarget ziwepcmp'),
    'Прочие встречи': 'mrnd* bhrnddst ectrvlr rnddsrt',
    'Общие диалоги и объекты': (
        'generic genmaria kcsulik ktgoo ncstulit obj_dude vcmainwk zcbrahmn '
        'zidcegrl zigengrv zimrdoor zimrholo zimrvend ziradio zitrapbk'),
}
GAME = {
    'Окружение': 'pro_scen pro_wall pro_tile pro_misc',
    'Имена и описания персонажей': 'scrname pro_crit',
    'Предметы': 'pro_item',
    'Пип-Бой, журнал и карты': 'pipboy quests map worldmap',
    'Боевые реплики': 'combatai cmbatai2',
    'Интерфейс и системные сообщения': (
        'combat custom dbox editor intrface inventry item lsgame misc options '
        'perk proto script skill skilldex stat trait ce scrnset'),
}


def group(path, groups):
    name = Path(path).stem.lower()
    for label, patterns in groups.items():
        for pattern in patterns.split():
            if name == pattern or (pattern.endswith('*') and name.startswith(pattern[:-1])):
                return label
    raise ValueError(f'Добавьте в план новый файл {path}')


def report(name):
    with (REPORTS / (name + '.tsv')).open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.reader(stream, delimiter='\t')
        next(rows)
        yield from rows


def number(n):
    return f'{n:,}'.replace(',', ' ')


def messages(n):
    last = n % 10 if n % 100 not in range(11, 15) else 0
    word = 'сообщение' if last == 1 else 'сообщения' if last in (2, 3, 4) else 'сообщений'
    return f'{number(n)} {word}'


def main():
    reviewed = {key.lower() for key in json.loads((ROOT / 'ru/reviewed.json').read_text('utf8'))}
    reviewed_game = {key.lower() for key in json.loads((ROOT / 'ru/reviewed_game.json').read_text('utf8'))}
    verified = json.loads((REPORTS / 'verification.json').read_text('utf8'))
    scripts = MOD / 'scripts'
    listed = {line.partition(';')[0].strip().lower()
              for line in (scripts / 'scripts.lst').read_text('latin1').splitlines()}
    compiled = {p.name.lower() for p in scripts.glob('*.int')}
    paired = compiled & listed
    flags = Counter(row[0] for row in report('review'))
    entries = defaultdict(Counter)
    markers = Counter()
    for path, i, source, original, translation in report('bilingual'):
        if (path.lower() == 'game/editor.msg' and i == '1012' and source == 'fixed'
                and original == translation and original.endswith("DON'T TRANSLATE THIS")):
            markers[path] += 1
        entries[path][source] += 1
        if (path.lower() == 'game/pipboy.msg' and source == 'fixed'
                and original == translation and original in ('**END-PAR**', '**END-DISK**')):
            markers[path] += 1

    totals = {label: Counter() for label in [*DIALOG, *GAME]}
    rows = []
    for path, count, author, term, base, mt, fixed in report('files'):
        if not path.startswith(('dialog/', 'game/')):
            continue
        dialog = path.startswith('dialog/')
        label = group(path, DIALOG if dialog else GAME)
        done = Path(path).name.lower() in (reviewed if dialog else reviewed_game)
        sources = entries[path]
        size = sum(sources.values())
        expected = [int(x) for x in (author, term, base, mt)]
        if ([sources[k] for k in ('author', 'term', 'base', 'mt')] != expected
                or int(count) != sum(expected) + int(fixed) or size > int(count)
                or (done and size != sources['author'] + markers[path])):
            raise ValueError(f'Расхождение отчетов по {path}. Повторите сборку и проверку.')
        status = 'Вычитано' if done else ('Есть отдельные правки' if sources['author'] else 'В очереди')
        script = Path(path).stem.lower() + '.int'
        if not dialog and not done:
            status = 'Есть автоперевод' if sources['mt'] else 'Сверить по контексту'
        rows.append([label, path, status, size, *expected, sources['fixed'], flags[path],
                     ('да' if script in compiled else 'нет') if dialog else '',
                     ('да' if script in listed else 'нет') if dialog else ''])
        totals[label].update(files=1, size=size, done=int(done), read=size if done else 0,
                             mt=sources['mt'], flags=flags[path])
        if dialog and not done:
            totals[label].update(edits=sources['author'], term=sources['term'],
                                 fixed=sources['fixed'], manual=int(script not in paired))

    d = sum((totals[key] for key in DIALOG), Counter())
    g = sum((totals[key] for key in GAME), Counter())
    if (len({row[1].lower() for row in rows}) != len(rows)
            or d['files'] != verified['dialog_files'] or len(rows) != verified['msg_files']
            or d['done'] != len(reviewed) or d['done'] != verified['reviewed_dialog_files']
            or d['read'] != verified['reviewed_dialog_entries']
            or g['done'] != len(reviewed_game) or g['done'] != verified.get('reviewed_game_files', 0)
            or g['read'] != verified.get('reviewed_game_entries', 0)):
        raise ValueError('Реестр и отчеты расходятся. Выполните build.py и verify.py.')

    pct = f"{100 * d['read'] / d['size']:.1f}".removesuffix('.0').replace('.', ',')
    lines = [
        f"**Вычитано {number(d['read'])} из {number(d['size'])} непустых сообщений "
        f"диалогов ({pct} %).** В реестре {d['done']} из {d['files']} файлов.",
        '',
    ]
    if d['done'] != d['files']:
        lines += [
            '| Осталось по этапам | Файлов | Сообщений | Из них автоперевод |',
            '|---|---:|---:|---:|',
        ]
        for key in DIALOG:
            t = totals[key]
            if t['files'] > t['done']:
                lines.append(f"| {key} | {t['files'] - t['done']} | {number(t['size'] - t['read'])} "
                             f"| {number(t['mt'])} |")
        lines += [
            f"| **Всего** | **{d['files'] - d['done']}** | **{number(d['size'] - d['read'])}** "
            f"| **{number(d['mt'])}** |",
            '',
            f"В незавершённых файлах помимо автоперевода учтены отдельные правки "
            f"({number(d['edits'])}), переводы по словарю и правилам ({number(d['term'])}) "
            f"и строки, сохранённые в исходном виде ({number(d['fixed'])}).",
            '',
            f"Файлов в очереди без одноимённого INT или записи в scripts.lst — {d['manual']}.",
            '',
        ]
    else:
        lines += ['В диалогах машинных строк не осталось.', '']
    lines += [
        f"**Вне диалогов вычитано {number(g['read'])} из {number(g['size'])} непустых сообщений.** "
        + (f"Осталось вычитать {messages(g['size'] - g['read'])}." if g['size'] != g['read']
           else "Все игровые таблицы MSG прошли вычитку."),
        '',
        '| Игровые сообщения вне диалогов | Вычитано файлов | Непустых сообщений | Из них автоперевод |',
        '|---|---:|---:|---:|',
    ]
    for key in GAME:
        t = totals[key]
        lines.append(f"| {key} | {t['done']}/{t['files']} | {number(t['size'])} | {number(t['mt'])} |")
    lines += [
        f"| **Всего** | **{g['done']}/{g['files']}** | **{number(g['size'])}** | **{number(g['mt'])}** |",
        '',
        f"[Отметки для проверки](review.tsv) распределились по диалогам "
        f"({d['flags']}) и игровым сообщениям ({g['flags']}).",
    ]
    with (REPORTS / 'plan.tsv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(['Этап', 'Файл', 'Статус', 'Непустых', 'Редактура', 'Словарь', 'Fallout 2',
                         'Автоперевод', 'Сохранено', 'Отметки', 'Свой INT', 'В scripts.lst'])
        order = {key: i for i, key in enumerate(totals)}
        writer.writerows(sorted(rows, key=lambda row: (order[row[0]], row[1].lower())))
    (REPORTS/'plan.md').write_text('\n'.join(lines) + '\n', encoding='utf8')
    print(lines[0].replace('**', ''))


if __name__ == '__main__':
    main()
