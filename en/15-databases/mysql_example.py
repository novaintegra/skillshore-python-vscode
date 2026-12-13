# MySQL or MariaDB with PyMySQL (the same code works for both). Needs a MySQL or MariaDB server and: pip install -r requirements-db.txt
# Not tested against a real server in this repository. Credentials come from the environment (.env), never from code.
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
        cur.execute("SELECT name, price FROM products WHERE price > %s ORDER BY price", (5000,))   # MySQL uses %s
        for row in cur.fetchall():
            print(row["name"], row["price"])
