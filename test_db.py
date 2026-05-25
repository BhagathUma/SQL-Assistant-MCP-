import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM customers")

results = cursor.fetchall()

print(results)

conn.close()