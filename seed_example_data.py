import sqlite3

from example_data import generate_example_org_chart
from server import _initialize_db, _write_employees


def main():
    conn = sqlite3.connect('org_chart.db')
    conn.row_factory = sqlite3.Row
    try:
        _initialize_db(conn, seed_if_empty=False)
        _write_employees(conn, generate_example_org_chart())
        conn.commit()
    finally:
        conn.close()

    print('Seeded org_chart.db with generated example data')


if __name__ == '__main__':
    main()
