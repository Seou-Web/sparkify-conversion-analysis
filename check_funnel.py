"""Rebuild the user funnel from a local JSON Lines file."""
import argparse
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent
EXPECTED = dict(identified_users=225, free_users=195, initially_free=177,
                visitors=168, converted_from_free=131, converted_after_visit=131,
                nonconverters=37, submissions=159, paid_next=159)


def load(path):
    with path.open(encoding='utf-8-sig') as f:
        for i, line in enumerate(f, 1):
            if not line.strip():
                continue
            event = json.loads(line)
            uid = event['userId']
            if uid is None or not str(uid).strip():
                continue
            yield (i, str(uid).strip(), int(event['ts']), int(event['sessionId']),
                   int(event.get('itemInSession', i)), event['level'], event['page'])


def funnel(path):
    db = sqlite3.connect(':memory:')
    try:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE events (src_row INTEGER, user_id TEXT, ts INTEGER, '
                   'session_id INTEGER, item_no INTEGER, level TEXT, page TEXT)')
        db.executemany('INSERT INTO events VALUES (?, ?, ?, ?, ?, ?, ?)', load(path))
        sql = (ROOT / 'funnel.sql').read_text(encoding='utf-8')
        return dict(db.execute(sql).fetchone())
    finally:
        db.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    result = funnel(parser.parse_args().path)
    for key, value in result.items():
        print(f'{key:25} {value:5}  expected {EXPECTED[key]:5}')
    if result != EXPECTED:
        raise SystemExit('Results differ from the report. Check the input and event order.')
