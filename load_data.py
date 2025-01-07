import sqlite3
import json

def load_data():
    conn = sqlite3.connect('org_chart.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id TEXT PRIMARY KEY,
            parentId TEXT,
            name TEXT,
            size INTEGER,
            head TEXT,
            members TEXT
        )
    ''')

    with open('ombergsliden.json', 'r') as f:
        data = json.load(f)

    for item in 
        cursor.execute('''
            INSERT INTO employees (id, parentId, name, size, head, members)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (item['id'], item['parentId'], item['name'], item.get('size'), item['head'], json.dumps(item['members'])))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    load_data()
    print("Data loaded into org_chart.db")
