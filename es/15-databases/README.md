# Lección 15: bases de datos

Usas SQLite (incluido en Python) para consultar, insertar y manejar transacciones con parámetros. Incluye ejemplos de MySQL o MariaDB (`mysql_example.py`) y SQL Server (`mssql_example.py`) que usan las bases del repositorio de SQL.

```bash
python 15-databases/main.py
```

## Para practicar

1. Agrega una función que reciba un precio mínimo y devuelva los productos más caros.
2. Con MySQL o SQL Server: instala `requirements-db.txt`, define las variables de entorno y ejecuta el ejemplo.

## Variables de entorno y drivers (Windows y Mac)

- **Windows (PowerShell):** `$env:MYSQL_USER = "usuario"`. **Mac:** `export MYSQL_USER=usuario`. Igual para `MYSQL_PASSWORD`, `MSSQL_USER` y `MSSQL_PASSWORD`.
- **SQL Server:** necesitas el *ODBC Driver 18 for SQL Server* de Microsoft. En Windows se instala con el instalador de Microsoft; en Mac, con Homebrew (`brew install unixodbc`, y el driver de Microsoft desde su documentación). Esto no se probó aquí.
