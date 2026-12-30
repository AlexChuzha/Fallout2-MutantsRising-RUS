"""Собрать и проверить перевод на основе отдельной установки Mutants Rising."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def overlay_files(folder):
    files = set()
    for path in folder.rglob('*'):
        if path.is_file():
            if not path.resolve().is_relative_to(folder.resolve()):
                raise SystemExit(f'Путь за пределами папки перевода: {path}')
            files.add(path.relative_to(folder))
    return files


def compare(update):
    built = ROOT / 'build/mr_ru'
    ready = ROOT / 'mods/mr_ru'
    for folder in (built, ready):
        if folder.resolve() != folder:
            raise SystemExit(f'Проверьте путь к папке перевода: {folder}')
    expected = overlay_files(built)
    extra = overlay_files(ready) - expected
    if extra:
        raise SystemExit(f'Лишние файлы в mods/mr_ru, проверьте вручную: {sorted(extra)}')
    changed = []
    for name in sorted(expected):
        path = ready / name
        if not path.resolve().is_relative_to(ready):
            raise SystemExit(f'Путь за пределами mods/mr_ru: {path}')
        data = (built / name).read_bytes()
        if path.is_file() and path.read_bytes() == data:
            continue
        changed.append(name)
        if update:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            if path.read_bytes() != data:
                raise SystemExit(f'Ошибка записи {path}')
    if changed and not update:
        for name in changed[:15]:
            print(name)
        raise SystemExit(f'Расхождений с mods/mr_ru: {len(changed)}. Для обновления используйте --update.')
    print(f'Проверено файлов в mods/mr_ru: {len(expected)}. Обновлено: {len(changed)}.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mod', type=Path, help='Папка MutantsRising с mods/mr, ce.dat и f2_res.dat')
    parser.add_argument('--game', type=Path, help='Папка с master.dat, по умолчанию родительская папка мода')
    parser.add_argument('--update', action='store_true', help='Обновить готовые файлы в mods/mr_ru репозитория')
    args = parser.parse_args()
    mod = args.mod.resolve()
    game = args.game.resolve() if args.game else mod.parent
    if mod == ROOT:
        parser.error('Укажите отдельную папку оригинального мода.')
    for required in ['mods/mr/text/english/game/quests.msg', 'ce.dat', 'f2_res.dat']:
        if not (mod / required).is_file():
            parser.error(f'В папке мода не найден {required}')
    if args.game and not (game / 'master.dat').is_file():
        parser.error('В папке игры не найден master.dat')
    env = dict(os.environ, MR_ROOT=str(mod), FALLOUT2_ROOT=str(game))

    def run(script, *argv):
        print(f'\n>>> {script}.py', flush=True)
        subprocess.run([sys.executable, '-X', 'utf8', ROOT / 'tools' / (script + '.py'), *argv],
                       cwd=ROOT, env=env, check=True)

    run('build')
    run('verify')
    for test in ('text', 'scenes', 'pipboy', 'names', 'cross'):
        run('check_' + test)
    if (game / 'master.dat').is_file():
        for test in ('items', 'combat', 'interface'):
            run('check_' + test)
    else:
        print('Нет master.dat. Пропущены проверки по архивам Fallout 2, включая часть подстановок имён.')
    run('plan')
    run('verify', '--zip')
    compare(args.update)


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
