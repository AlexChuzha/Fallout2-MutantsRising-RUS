"""Read the original files without changing the game or mod."""
from pathlib import Path
import os
import hashlib
import json
import re
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
# Проект читает внешний мод и никогда не собирает его в репозитории.
MR = Path(os.environ.get('MR_ROOT', ROOT / 'MutantsRising')).resolve()
FALLOUT = Path(os.environ.get('FALLOUT2_ROOT', MR.parent)).resolve()
MOD = MR / 'mods/mr'
TEXT = MOD / 'text/english'
MSG = re.compile(rb'\{(\d+)\}\s*\{([^{}]*)\}\s*\{([^{}]*)\}')
CUT = re.compile(rb'^([ \t]*(?:\d+:)?[ \t]*)([^\r\n]*?)([ \t]*)\r?$', re.M)
TECH = {'mvar.msg', 'gvar.msg'}
TABLE = str.maketrans({'ё':'е','Ё':'Е','–':'-','—':'-','‑':'-','−':'-', '…':'...',
                       '«':'"','»':'"','“':'"','”':'"','„':'"','‘':"'",'’':"'",'´':"'",
                       '\xa0':' ', '№':'N','°':' град.', '́':'', 'ó':'o','ћ':'т',
                       'ѕ':'с','Ќ':'К','¬':'-', '�':'?'})


def normalize(s):
    return s.translate(TABLE)


def keyed(path):
    out = {}
    for row in path.read_text('utf8').splitlines():
        if row.strip():
            key, val = row.split(' ',1)
            if int(key) in out:
                raise ValueError((path,key))
            # В диагностике движка оставляем два знака обратной косой и n.
            literal = (path.stem.lower(), int(key)) in {('proto', 550), ('proto', 551), ('skill', 510)}
            out[int(key)] = val if literal else val.replace('\\n','\n')
    return out


def dat(path, *, only=None, include_all=False):
    with path.open('rb') as f:
        f.seek(-8, 2)
        size, end = struct.unpack('<II', f.read(8))
        if end != path.stat().st_size:
            raise ValueError(path)
        f.seek(-size - 8, 2)
        def number():
            return int.from_bytes(f.read(4), 'little')
        for _ in range(number()):
            name = f.read(number()).decode('latin1').replace('\\', '/').lower()
            compressed, length, packed, offset = struct.unpack('<BIII', f.read(13))
            if only is not None:
                if name not in only:
                    continue
            elif not include_all and not name.startswith(('text/english/', 'font')) and not name.endswith('.ini'):
                continue
            pos = f.tell()
            f.seek(offset)
            data = f.read(packed)
            if compressed:
                data = zlib.decompress(data)
            if len(data) != length:
                raise ValueError(name)
            f.seek(pos)
            yield name, data


def read_list(path):
    return [s.partition(';')[0].strip().lower() for s in path.read_text('latin1').splitlines()]


def read_prototypes(game, folder):
    # Номер в LST считается с единицы. Имя файла и внутренний PID
    # могут отличаться от позиции (например, critters.lst 499–503).
    prefix = f'proto/{folder}/'
    base = MOD / prefix
    names = read_list(base / f'{folder}.lst')
    needed = {prefix + f for f in names if not (base / f).is_file()}
    archive = {}
    for filename in ('PATCH000.DAT', 'master.dat'):
        if (game / filename).is_file() and needed:
            for path, data in dat(game / filename, only=needed):
                archive[path] = (filename, data)
            needed.difference_update(archive)
    if needed:
        raise FileNotFoundError(f'В {game} не найдены прототипы ({len(needed)}). Пример {min(needed)}')
    for pid, name in enumerate(names, 1):
        p = base / name
        source, data = ('mr', p.read_bytes()) if p.is_file() else archive[prefix + name]
        yield pid, name, source, data


def decode(raw):
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('cp1252')


def files():
    for path in sorted(TEXT.rglob('*.msg')):
        if path.name.lower() not in TECH:
            yield path, MSG, 3
    for path in sorted((TEXT / 'cuts').glob('*.txt')):
        yield path, CUT, 2


def paragraphs():
    group = []
    for raw_id, _, raw in MSG.findall((TEXT / 'game/pipboy.msg').read_bytes()):
        n = int(raw_id)
        if n < 1000:
            continue
        s = decode(raw).strip()
        if s and not s.startswith('**END-'):
            group.append((n,s))
        else:
            if group:
                yield group
            group = []
    if group:
        yield group


# К действующим Movie7 и Movie8 мод оставил SVE под прежними именами.
MOVIE_ALIASES = {'elko_attack_m.sve': 'car.sve', 'elko_attack_f.sve': 'cartucci.sve'}


def recovered_cuts():
    """Восстановленные по голосу рассказчика исходные строки. Не изменяют mr."""
    records = json.loads((ROOT/'ru/recovered_cuts.json').read_text('utf8'))
    if set(records) != {f'mr_kh{i}' for i in range(4, 8)}:
        raise ValueError('Check narrator-only endings')
    for key, record in records.items():
        name = key + '.txt'
        voice = MOD/f'sound/speech/narrator/{key}.acm'
        if (TEXT/'cuts'/name).exists() or hashlib.sha256(voice.read_bytes()).hexdigest() != record['sha256']:
            raise ValueError(f'Check original text and narration for {name}')
        data = ''.join(f'{i}:{s}\n' for i,s in enumerate(record['lines'], 1))
        yield name, data.encode('utf8')
