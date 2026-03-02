import sqlite3

from data_access import initialize_db, write_employees
from sample_data import generate_example_org_chart


def main():
    conn = sqlite3.connect('org_chart.db')
    conn.row_factory = sqlite3.Row
    try:
        initialize_db(conn, seed_if_empty=False)
        write_employees(conn, generate_example_org_chart())
        conn.commit()
    finally:
        conn.close()

    print('Seeded org_chart.db with generated example data')


if __name__ == '__main__':
    main()
