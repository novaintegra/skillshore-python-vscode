# Lesson 18: cells in a .py file (VS Code runs them one by one with "Run Cell")

# %% [markdown]
# # Sales analysis
# Each block that starts with `# %%` is a cell.

# %%
from pathlib import Path
import pandas as pd

DATA = Path("data") if Path("data").exists() else Path("../data")   # works from the repository root or from this folder
sales = pd.read_csv(DATA / "sales.csv", parse_dates=["date"])
sales["amount"] = sales["quantity"] * sales["unit_price"]
sales.head()

# %%
by_city = sales.groupby("city")["amount"].sum().sort_values(ascending=False)
by_city

# %%
by_city.plot(kind="bar", title="Sales by city")
