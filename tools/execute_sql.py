from tools.db import get_connection

def execute_sql(query):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(query)

        results = cursor.fetchall()

        conn.close()

        return results

    except Exception as e:
        return str(e)