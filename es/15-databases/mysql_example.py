# MySQL o MariaDB con PyMySQL (el mismo código sirve para ambos). Necesita un servidor MySQL o MariaDB y: pip install -r requirements-db.txt
# No se probó contra un servidor real en este repositorio. Las credenciales vienen del entorno (.env), nunca del código.
import os
import pymysql

conn = pymysql.connect(
    host=os.environ.get("MYSQL_HOST", "localhost"),
    user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    database=os.environ.get("MYSQL_DATABASE", "skillshore_shop"),
    charset="utf8mb4",
    cursorclass=pymysql.cursors.DictCursor,
)

with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT name, price FROM products WHERE price > %s ORDER BY price", (5000,))   # MySQL usa %s
        for row in cur.fetchall():
            print(row["name"], row["price"])
