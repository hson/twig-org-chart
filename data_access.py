import json
import sqlite3

from sample_data import generate_example_org_chart

EMPLOYEES_TABLE_SCHEMA = """
CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    parentId TEXT,
    name TEXT,
    size INTEGER,
    head TEXT,
    members TEXT,
    raw_json TEXT
)
"""


def connect_db(db_file):
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    return conn


def write_employees(conn, nodes):
    conn.execute('DELETE FROM employees')
    for node in nodes:
        conn.execute(
            """
            INSERT INTO employees (id, parentId, name, size, head, members, raw_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                node.get('id'),
                node.get('parentId'),
                node.get('name'),
                node.get('size'),
                node.get('head', ''),
                json.dumps(node.get('members', []), ensure_ascii=False),
                json.dumps(node, ensure_ascii=False),
            ),
        )


def initialize_db(conn, seed_if_empty=True):
    conn.execute(EMPLOYEES_TABLE_SCHEMA)
    columns = {
        row['name'] for row in conn.execute('PRAGMA table_info(employees)').fetchall()
    }
    if 'raw_json' not in columns:
        conn.execute('ALTER TABLE employees ADD COLUMN raw_json TEXT')

    if seed_if_empty:
        count = conn.execute('SELECT COUNT(*) as count FROM employees').fetchone()['count']
        if count == 0:
            write_employees(conn, generate_example_org_chart())

    conn.commit()


def deserialize_row(row):
    raw = row['raw_json']
    if raw:
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            pass

    members = row['members']
    parsed_members = []
    if members:
        try:
            parsed_members = json.loads(members)
        except json.JSONDecodeError:
            parsed_members = []

    return {
        'id': row['id'],
        'parentId': row['parentId'],
        'name': row['name'],
        'size': row['size'],
        'head': row['head'] or '',
        'members': parsed_members,
    }


def read_employees(db_file):
    with connect_db(db_file) as conn:
        initialize_db(conn)
        rows = conn.execute(
            'SELECT id, parentId, name, size, head, members, raw_json FROM employees'
        ).fetchall()
        return [deserialize_row(row) for row in rows]


def replace_employees(db_file, nodes):
    with connect_db(db_file) as conn:
        initialize_db(conn, seed_if_empty=False)
        conn.execute('BEGIN')
        write_employees(conn, nodes)
        conn.commit()
