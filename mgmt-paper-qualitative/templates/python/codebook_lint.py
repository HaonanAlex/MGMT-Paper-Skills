from __future__ import annotations

import csv
from pathlib import Path

REQUIRED = {'code_id', 'level', 'code_name', 'definition', 'inclusion_rule', 'exclusion_rule'}


def main() -> None:
    path = Path('codebook.csv')
    rows = list(csv.DictReader(path.open(encoding='utf-8-sig')))
    missing = REQUIRED - set(rows[0]) if rows else REQUIRED
    if missing:
        raise SystemExit(f'Missing columns: {sorted(missing)}')
    ids = [row['code_id'] for row in rows]
    if len(ids) != len(set(ids)):
        raise SystemExit('Duplicate code_id found')
    empty_defs = [row['code_id'] for row in rows if not row['definition'].strip()]
    if empty_defs:
        raise SystemExit(f'Empty definitions: {empty_defs}')
    print(f'OK: {len(rows)} codes')


if __name__ == '__main__':
    main()
