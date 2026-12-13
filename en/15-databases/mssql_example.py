# SQL Server with pyodbc. Needs a SQL Server, the "ODBC Driver 18 for SQL Server" and: pip install -r requirements-db.txt
# Not tested against a real server in this repository. Credentials come from the environment (.env), never from code.
import os
import pyodbc

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.environ.get('MSSQL_HOST', 'localhost')};"
    f"DATABASE={os.environ.get('MSSQL_DATABASE', 'skillshore_shop')};"
    f"UID={os.environ['MSSQL_USER']};PWD={os.environ['MSSQL_PASSWORD']};"
    "TrustServerCertificate=yes;"        # for practice on your own computer only
)

with pyodbc.connect(conn_str) as conn:
    cur = conn.cursor()
    cur.execute("SELECT name, price FROM products WHERE price > ? ORDER BY price", 5000)   # pyodbc uses ?
    for name, price in cur.fetchall():
        print(name, price)
