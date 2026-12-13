# Lesson 4: dictionaries (key-value pairs)
prices = {"Espresso": 4500, "Latte": 6500, "Cold Brew": 7000}

print(prices["Latte"])
print(prices.get("Mocha"), prices.get("Mocha", 0))   # get() does not fail if the key is missing

prices["Mocha"] = 7500        # add or change
prices.update({"Latte": 6800, "Cortado": 5000})
del prices["Cortado"]

for name, price in prices.items():
    print(f"{name}: {price}")
print(list(prices.keys()), list(prices.values()), "Latte" in prices)

# Nested dictionaries: the typical shape of JSON
customer = {"name": "Ana", "city": "Bogotá", "orders": [{"id": 1, "total": 14000}, {"id": 3, "total": 15500}]}
print(customer["orders"][1]["total"], sum(o["total"] for o in customer["orders"]))

# A very common pattern: counting things
sold = ["Latte", "Espresso", "Latte", "Latte", "Espresso"]
counts = {}
for item in sold:
    counts[item] = counts.get(item, 0) + 1
print(counts)

# Dictionary comprehension
with_vat = {name: round(price * 1.19) for name, price in prices.items()}
print(with_vat)
