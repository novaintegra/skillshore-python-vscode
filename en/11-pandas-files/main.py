# Lesson 11: pandas and CSV / Excel files
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"      # the repository's data/ folder
OUT = Path(__file__).resolve().parent.parent / "output"     # results are saved here (not pushed to Git)
OUT.mkdir(exist_ok=True)

# Load a CSV
sales = pd.read_csv(DATA / "sales.csv", parse_dates=["date"])
print(sales.head())
print(sales.shape, list(sales.columns))
print(sales.dtypes)

# Load an Excel file (needs openpyxl)
sales_xlsx = pd.read_excel(DATA / "sales.xlsx", sheet_name="sales")
print("Same content as the CSV:", len(sales_xlsx) == len(sales))

# New columns and filters
sales["amount"] = sales["quantity"] * sales["unit_price"]
big = sales[sales["amount"] > 20000]
print(len(big))

# Group
by_city = sales.groupby("city")["amount"].sum().sort_values(ascending=False)
print(by_city)

by_product = sales.groupby("product").agg(units=("quantity", "sum"), revenue=("amount", "sum"))
print(by_product.sort_values("revenue", ascending=False))

# Pivot table
pivot = sales.pivot_table(index="city", columns="product", values="amount", aggfunc="sum", fill_value=0)
print(pivot)

# Save results
by_city.to_csv(OUT / "revenue_by_city.csv")
with pd.ExcelWriter(OUT / "report.xlsx") as writer:
    by_product.to_excel(writer, sheet_name="by_product")
    pivot.to_excel(writer, sheet_name="pivot")
print("Files saved in", OUT.name)
