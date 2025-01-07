from flask import Flask, jsonify
import sqlite3
import json

app = Flask(__name__)

@app.route('/employees')
def get_employees():
    conn = sqlite3.connect('org_chart.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, parentId, name, size, head, members FROM employees")
    rows = cursor.fetchall()
    conn.close()

    employees = []
    for row in rows:
        members = json.loads(row[5]) if row[5] else []
        employees.append({
            'id': row[0],
            'parentId': row[1],
            'name': row[2],
            'size': row[3],
            'head': row[4],
            'members': members
        })
    return jsonify(employees)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
