import sqlite3
from flask import Flask, jsonify, request
from data_access import EMPLOYEES_TABLE_SCHEMA, read_employees, replace_employees
from validation import validate_employees_payload

app = Flask(__name__)
DB_FILE = 'org_chart.db'
HTML_FILE = 'org_chart.html'


def _get_db_file():
    return app.config.get('DB_FILE', DB_FILE)


@app.route('/employees')
def get_employees():
    try:
        data = read_employees(_get_db_file())
    except sqlite3.Error:
        return jsonify({'error': 'Unable to read employee data'}), 500

    return jsonify(data), 200

@app.route('/update_employees', methods=['POST'])
def update_employees():
    updated_data = request.get_json(silent=True)
    is_valid, error_message = validate_employees_payload(updated_data)
    if not is_valid:
        return jsonify({'error': error_message}), 400

    try:
        replace_employees(_get_db_file(), updated_data)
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
