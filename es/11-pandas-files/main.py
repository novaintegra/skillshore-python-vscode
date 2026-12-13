# Lección 11: pandas y archivos CSV / Excel
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"      # carpeta data/ del repositorio
OUT = Path(__file__).resolve().parent.parent / "output"     # aquí se guardan los resultados (no se sube a Git)
OUT.mkdir(exist_ok=True)

# Cargar un CSV
sales = pd.read_csv(DATA / "sales.csv", parse_dates=["date"])
print(sales.head())
print(sales.shape, list(sales.columns))
print(sales.dtypes)

# Cargar un Excel (necesita openpyxl)
sales_xlsx = pd.read_excel(DATA / "sales.xlsx", sheet_name="sales")
print("Mismo contenido que el CSV:", len(sales_xlsx) == len(sales))

# Columnas nuevas y filtros
sales["amount"] = sales["quantity"] * sales["unit_price"]
big = sales[sales["amount"] > 20000]
print(len(big))

# Agrupar
by_city = sales.groupby("city")["amount"].sum().sort_values(ascending=False)
print(by_city)

by_product = sales.groupby("product").agg(units=("quantity", "sum"), revenue=("amount", "sum"))
print(by_product.sort_values("revenue", ascending=False))

# Tabla dinámica
pivot = sales.pivot_table(index="city", columns="product", values="amount", aggfunc="sum", fill_value=0)
print(pivot)

# Guardar resultados
by_city.to_csv(OUT / "revenue_by_city.csv")
with pd.ExcelWriter(OUT / "report.xlsx") as writer:
    by_product.to_excel(writer, sheet_name="by_product")
    pivot.to_excel(writer, sheet_name="pivot")
print("Archivos guardados en", OUT.name)
