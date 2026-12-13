# Lección 12: gráficos con matplotlib
from pathlib import Path
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

sales = pd.read_csv(ROOT / "data" / "sales.csv", parse_dates=["date"])
sales["amount"] = sales["quantity"] * sales["unit_price"]

# 1. Barras: ventas por ciudad
by_city = sales.groupby("city")["amount"].sum().sort_values()
fig, ax = plt.subplots(figsize=(6, 4))
ax.barh(by_city.index, by_city.values, color="#2a6f97")
ax.set_title("Ventas por ciudad")
ax.set_xlabel("Pesos")
fig.tight_layout()
fig.savefig(OUT / "sales_by_city.png", dpi=150)

# 2. Línea: ventas por día
daily = sales.groupby("date")["amount"].sum()
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(daily.index, daily.values, marker="o")
ax.set_title("Ventas por día")
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig(OUT / "sales_per_day.png", dpi=150)

# 3. Dos gráficos en una figura
fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
by_product = sales.groupby("product")["quantity"].sum().sort_values(ascending=False)
left.bar(by_product.index, by_product.values)
left.set_title("Unidades por producto")
left.tick_params(axis="x", rotation=45)
right.hist(sales["amount"], bins=8, color="#8ab17d")
right.set_title("Distribución del valor de las ventas")
fig.tight_layout()
fig.savefig(OUT / "overview.png", dpi=150)

print("Gráficos guardados en", OUT.name, sorted(p.name for p in OUT.glob("*.png")))

# En tu computador se abre la ventana; sin pantalla (servidor) no hace falta
if matplotlib.get_backend().lower() != "agg":
    plt.show()
