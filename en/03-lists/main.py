# Lesson 3: lists (ordered and mutable)
menu = ["Espresso", "Latte", "Cold Brew"]

menu.append("Mocha")            # add at the end
menu.insert(1, "Cortado")       # add at a position
menu.remove("Latte")            # remove by value
last = menu.pop()               # remove and return the last
print(menu, "| removed:", last)

print(menu[0], menu[-1], menu[1:3], len(menu), "Espresso" in menu)

# Loop with for and enumerate
for position, item in enumerate(menu, start=1):
    print(position, item)

# Sorting
prices = [7000, 4500, 12000, 5500]
print(sorted(prices), sorted(prices, reverse=True), prices)   # sorted() does not change the original
prices.sort()                                                  # sort() does change it

# List comprehension: build a list from another
with_vat = [round(p * 1.19) for p in prices]
cheap = [p for p in prices if p < 6000]
print(with_vat, cheap, sum(prices), max(prices))

# Careful: assigning does NOT copy the list
alias = prices
copy = prices.copy()
alias.append(1)
print(prices == alias, prices == copy)
