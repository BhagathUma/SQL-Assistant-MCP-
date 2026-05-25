from tools.db import get_connection

def list_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table';
    """)

    tables = cursor.fetchall()

    conn.close()

    return tables

def describe_table(table_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA table_info({table_name})")

    schema = cursor.fetchall()

    conn.close()

    return schema   