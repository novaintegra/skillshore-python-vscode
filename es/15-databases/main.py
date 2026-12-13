# Lección 15: acceso a bases de datos con Python (SQLite, listo para ejecutar)
# SQLite viene con Python: no hay que instalar nada. Las mismas ideas sirven para MySQL y SQL Server (ver mysql_example.py y mssql_example.py).
import sqlite3

conn = sqlite3.connect(":memory:")          # base en memoria; usa "tienda.db" para guardar en un archivo
conn.row_factory = sqlite3.Row              # permite leer columnas por nombre
cur = conn.cursor()

cur.execute("""
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT NOT NULL,
        price REAL NOT NULL CHECK (price >= 0),
        stock INTEGER NOT NULL DEFAULT 0
    )
""")

# Consultas con parámetros (?): nunca construyas SQL pegando texto del usuario
cur.executemany(
    "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
    [("Espresso", 4500, 100), ("Latte", 6500, 80), ("Mug", 25000, 15)],
)
conn.commit()

for row in cur.execute("SELECT * FROM products WHERE price > ? ORDER BY price", (5000,)):
    print(row["name"], row["price"])

# Ejemplo de lo que NO se debe hacer: un texto malicioso cambiaría la consulta
user_text = "x' OR '1'='1"
unsafe = f"SELECT name FROM products WHERE name = '{user_text}'"
print("Consulta peligrosa:", unsafe, "→", len(cur.execute(unsafe).fetchall()), "filas (¡devuelve todo!)")
safe = cur.execute("SELECT name FROM products WHERE name = ?", (user_text,)).fetchall()
print("Consulta con parámetro:", len(safe), "filas")

# Transacciones: todo o nada
try:
    with conn:                                   # confirma si todo sale bien, deshace si hay error
        conn.execute("UPDATE products SET stock = stock - 10 WHERE name = 'Mug'")
        conn.execute("INSERT INTO products (name, price) VALUES ('Broken', -1)")   # viola el CHECK
except sqlite3.IntegrityError as error:
    print("Se deshizo todo:", error)

print(conn.execute("SELECT stock FROM products WHERE name = 'Mug'").fetchone()["stock"])

# Con pandas
import pandas as pd
print(pd.read_sql_query("SELECT name, price FROM products", conn))
conn.close()
