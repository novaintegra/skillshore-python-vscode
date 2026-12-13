# Lección 13: gráficos estadísticos con seaborn
from pathlib import Path
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

sales = pd.read_csv(ROOT / "data" / "sales.csv", parse_dates=["date"])
sales["amount"] = sales["quantity"] * sales["unit_price"]

sns.set_theme(style="whitegrid")

# Barras con promedio e intervalo
plt.figure(figsize=(7, 4))
sns.barplot(data=sales, x="city", y="amount", hue="city", legend=False)
plt.title("Valor promedio de la venta por ciudad")
plt.tight_layout()
plt.savefig(OUT / "seaborn_bar.png", dpi=150)
plt.close()

# Caja: distribución por producto
plt.figure(figsize=(8, 4))
sns.boxplot(data=sales, x="product", y="amount", hue="product", legend=False)
plt.title("Distribución por producto")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUT / "seaborn_box.png", dpi=150)
plt.close()

# Mapa de calor: ciudad × producto
pivot = sales.pivot_table(index="city", columns="product", values="amount", aggfunc="sum", fill_value=0)
plt.figure(figsize=(8, 3.5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Ventas por ciudad y producto")
plt.tight_layout()
plt.savefig(OUT / "seaborn_heatmap.png", dpi=150)
plt.close()

print("Gráficos guardados en", OUT.name, sorted(p.name for p in OUT.glob("seaborn_*.png")))
