# Lesson 15: database access with Python (SQLite, ready to run)
# SQLite ships with Python: nothing to install. The same ideas apply to MySQL and SQL Server (see mysql_example.py and mssql_example.py).
import sqlite3

conn = sqlite3.connect(":memory:")          # in-memory database; use "shop.db" to save to a file
conn.row_factory = sqlite3.Row              # lets you read columns by name
cur = conn.cursor()

cur.execute("""
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT NOT NULL,
        price REAL NOT NULL CHECK (price >= 0),
        stock INTEGER NOT NULL DEFAULT 0
    )
""")

# Parametrized queries (?): never build SQL by pasting user text
cur.executemany(
    "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
    [("Espresso", 4500, 100), ("Latte", 6500, 80), ("Mug", 25000, 15)],
)
conn.commit()

for row in cur.execute("SELECT * FROM products WHERE price > ? ORDER BY price", (5000,)):
    print(row["name"], row["price"])

# What NOT to do: malicious text would change the query
user_text = "x' OR '1'='1"
unsafe = f"SELECT name FROM products WHERE name = '{user_text}'"
print("Dangerous query:", unsafe, "→", len(cur.execute(unsafe).fetchall()), "rows (returns everything!)")
safe = cur.execute("SELECT name FROM products WHERE name = ?", (user_text,)).fetchall()
print("Parametrized query:", len(safe), "rows")

# Transactions: all or nothing
try:
    with conn:                                   # commits if all goes well, rolls back on error
        conn.execute("UPDATE products SET stock = stock - 10 WHERE name = 'Mug'")
        conn.execute("INSERT INTO products (name, price) VALUES ('Broken', -1)")   # violates the CHECK
except sqlite3.IntegrityError as error:
    print("Everything rolled back:", error)

print(conn.execute("SELECT stock FROM products WHERE name = 'Mug'").fetchone()["stock"])

# With pandas
import pandas as pd
print(pd.read_sql_query("SELECT name, price FROM products", conn))
conn.close()
