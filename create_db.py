import sqlite3

# Connect to database
conn = sqlite3.connect("database.db")

# Create cursor
cursor = conn.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    amount INTEGER
)
""")

# Insert customers
customers = [
    (1, "Alice"),
    (2, "Bob"),
    (3, "Charlie")
]

cursor.executemany(
    "INSERT INTO customers VALUES (?, ?)",
    customers
)

# Insert orders
orders = [
    (1, 1, 500),
    (2, 2, 1000),
    (3, 1, 700)
]

cursor.executemany(
    "INSERT INTO orders VALUES (?, ?, ?)",
    orders
)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database created successfully!")