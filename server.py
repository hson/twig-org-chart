import json
import random
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_FILE = 'org_chart.db'
HTML_FILE = 'org_chart.html'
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


def _member_names(prefix, count):
    return [f"{prefix} Member {i + 1}" for i in range(count)]


def generate_example_org_chart(seed=42):
    rng = random.Random(seed)

    nodes = [
        {
            "id": "org_root",
            "name": "Example Community Organization",
            "head": "Executive Lead",
            "members": _member_names("Board", 6),
            "parentId": None,
            "size": 200,
            "tags": ["Board"],
        },
    ]

    top_level_teams = [
        ("operations", "Operations Team"),
        ("programs", "Programs Team"),
        ("events", "Events Team"),
        ("marketing", "Marketing Team"),
        ("partnerships", "Partnerships Team"),
        ("support", "Volunteer Support Team"),
    ]

    for team_id, team_name in top_level_teams:
        nodes.append(
            {
                "id": team_id,
                "name": team_name,
                "head": f"{team_name} Lead",
                "members": _member_names(team_name.split()[0], rng.randint(2, 4)),
                "parentId": "org_root",
                "size": 140,
            }
        )

    subteams = [
        ("operations_planning", "Planning", "operations"),
        ("operations_facilities", "Facilities", "operations"),
        ("programs_youth", "Youth Program", "programs"),
        ("programs_adult", "Adult Program", "programs"),
        ("events_logistics", "Event Logistics", "events"),
        ("events_speakers", "Speaker Coordination", "events"),
        ("marketing_web", "Web & Content", "marketing"),
        ("marketing_social", "Social Media", "marketing"),
        ("support_onboarding", "Volunteer Onboarding", "support"),
        ("support_scheduling", "Volunteer Scheduling", "support"),
    ]

    for node_id, node_name, parent_id in subteams:
        nodes.append(
            {
                "id": node_id,
                "name": node_name,
                "head": f"{node_name} Lead",
                "members": _member_names(node_name.split()[0], rng.randint(1, 3)),
                "parentId": parent_id,
                "size": 130,
            }
        )

    return nodes


def _get_db_file():
    return app.config.get('DB_FILE', DB_FILE)


def _connect_db():
    conn = sqlite3.connect(_get_db_file())
    conn.row_factory = sqlite3.Row
    return conn


def _write_employees(conn, nodes):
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


def _initialize_db(conn, seed_if_empty=True):
    conn.execute(EMPLOYEES_TABLE_SCHEMA)
    columns = {
        row['name'] for row in conn.execute('PRAGMA table_info(employees)').fetchall()
    }
    if 'raw_json' not in columns:
        conn.execute('ALTER TABLE employees ADD COLUMN raw_json TEXT')

    if seed_if_empty:
        count = conn.execute('SELECT COUNT(*) as count FROM employees').fetchone()['count']
        if count == 0:
            _write_employees(conn, generate_example_org_chart())

    conn.commit()


def _deserialize_row(row):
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


def _validate_employees(payload):
    if not isinstance(payload, list):
        return False, 'Payload must be a list of nodes'

    for index, node in enumerate(payload):
        if not isinstance(node, dict):
            return False, f'Node at index {index} must be an object'

        if not node.get('id'):
            return False, f'Node at index {index} is missing required field: id'

        if not node.get('name'):
            return False, f'Node at index {index} is missing required field: name'

        if 'members' in node and not isinstance(node['members'], list):
            return False, f'Node at index {index} field "members" must be a list'

    return True, None

@app.route('/employees')
def get_employees():
    try:
        with _connect_db() as conn:
            _initialize_db(conn)
            rows = conn.execute(
                'SELECT id, parentId, name, size, head, members, raw_json FROM employees'
            ).fetchall()
            data = [_deserialize_row(row) for row in rows]
    except sqlite3.Error:
        return jsonify({'error': 'Unable to read employee data'}), 500

    return jsonify(data), 200

@app.route('/update_employees', methods=['POST'])
def update_employees():
    updated_data = request.get_json(silent=True)
    is_valid, error_message = _validate_employees(updated_data)
    if not is_valid:
        return jsonify({'error': error_message}), 400

    try:
        with _connect_db() as conn:
            _initialize_db(conn, seed_if_empty=False)
            conn.execute('BEGIN')
            _write_employees(conn, updated_data)
            conn.commit()
    except sqlite3.Error:
        return jsonify({'error': 'Unable to write employee data'}), 500

    return jsonify({'status': 'ok'}), 200

@app.route('/')
def get_org_chart():
    try:
        with open(HTML_FILE, 'r', encoding='utf-8') as f:
            html = f.read()
    except FileNotFoundError:
        return jsonify({'error': f'{HTML_FILE} not found'}), 404
    except (PermissionError, OSError):
        return jsonify({'error': 'Unable to read chart HTML'}), 500

    return html, 200

if __name__ == '__main__':
    app.run(debug=True, port=5001)
