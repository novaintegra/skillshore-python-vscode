# Lesson 15: databases

You use SQLite (included with Python) to query, insert and manage transactions with parameters. It includes MySQL or MariaDB (`mysql_example.py`) and SQL Server (`mssql_example.py`) examples that use the databases from the SQL repository.

```bash
python 15-databases/main.py
```

## Practice

1. Add a function that takes a minimum price and returns the more expensive products.
2. With MySQL or SQL Server: install `requirements-db.txt`, set the environment variables and run the example.

## Environment variables and drivers (Windows and Mac)

- **Windows (PowerShell):** `$env:MYSQL_USER = "user"`. **Mac:** `export MYSQL_USER=user`. Same for `MYSQL_PASSWORD`, `MSSQL_USER` and `MSSQL_PASSWORD`.
- **SQL Server:** you need Microsoft's *ODBC Driver 18 for SQL Server*. On Windows it installs with Microsoft's installer; on Mac, with Homebrew (`brew install unixodbc`, plus Microsoft's driver from their documentation). This was not tested here.
