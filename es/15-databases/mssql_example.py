# SQL Server con pyodbc. Necesita un servidor SQL Server, el "ODBC Driver 18 for SQL Server" y: pip install -r requirements-db.txt
# No se probó contra un servidor real en este repositorio. Las credenciales vienen del entorno (.env), nunca del código.
import os
import pyodbc

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.environ.get('MSSQL_HOST', 'localhost')};"
    f"DATABASE={os.environ.get('MSSQL_DATABASE', 'skillshore_shop')};"
    f"UID={os.environ['MSSQL_USER']};PWD={os.environ['MSSQL_PASSWORD']};"
    "TrustServerCertificate=yes;"        # solo para practicar en tu computador
)

with pyodbc.connect(conn_str) as conn:
    cur = conn.cursor()
    cur.execute("SELECT name, price FROM products WHERE price > ? ORDER BY price", 5000)   # pyodbc usa ?
    for name, price in cur.fetchall():
        print(name, price)
