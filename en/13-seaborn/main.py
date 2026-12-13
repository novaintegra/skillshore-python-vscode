# Lesson 13: statistical charts with seaborn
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

# Bars with mean and interval
plt.figure(figsize=(7, 4))
sns.barplot(data=sales, x="city", y="amount", hue="city", legend=False)
plt.title("Average sale value by city")
plt.tight_layout()
plt.savefig(OUT / "seaborn_bar.png", dpi=150)
plt.close()

# Box: distribution per product
plt.figure(figsize=(8, 4))
sns.boxplot(data=sales, x="product", y="amount", hue="product", legend=False)
plt.title("Distribution per product")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUT / "seaborn_box.png", dpi=150)
plt.close()

# Heatmap: city × product
pivot = sales.pivot_table(index="city", columns="product", values="amount", aggfunc="sum", fill_value=0)
plt.figure(figsize=(8, 3.5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Sales by city and product")
plt.tight_layout()
plt.savefig(OUT / "seaborn_heatmap.png", dpi=150)
plt.close()

print("Charts saved in", OUT.name, sorted(p.name for p in OUT.glob("seaborn_*.png")))
