# Lección 18: celdas en un archivo .py (VS Code las ejecuta una a una con "Run Cell")

# %% [markdown]
# # Análisis de ventas
# Cada bloque que empieza con `# %%` es una celda.

# %%
from pathlib import Path
import pandas as pd

DATA = Path("data") if Path("data").exists() else Path("../data")   # funciona desde la raíz o desde esta carpeta
sales = pd.read_csv(DATA / "sales.csv", parse_dates=["date"])
sales["amount"] = sales["quantity"] * sales["unit_price"]
sales.head()

# %%
by_city = sales.groupby("city")["amount"].sum().sort_values(ascending=False)
by_city

# %%
by_city.plot(kind="bar", title="Ventas por ciudad")
