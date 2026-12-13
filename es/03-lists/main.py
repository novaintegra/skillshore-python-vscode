# Lección 3: listas (ordenadas y modificables)
menu = ["Espresso", "Latte", "Cold Brew"]

menu.append("Mocha")            # agregar al final
menu.insert(1, "Cortado")       # agregar en una posición
menu.remove("Latte")            # quitar por valor
last = menu.pop()               # quitar y devolver el último
print(menu, "| quitado:", last)

print(menu[0], menu[-1], menu[1:3], len(menu), "Espresso" in menu)

# Recorrer con for y enumerate
for position, item in enumerate(menu, start=1):
    print(position, item)

# Ordenar
prices = [7000, 4500, 12000, 5500]
print(sorted(prices), sorted(prices, reverse=True), prices)   # sorted() no cambia la original
prices.sort()                                                  # sort() sí la cambia

# Comprensión de listas: crear una lista a partir de otra
with_vat = [round(p * 1.19) for p in prices]
cheap = [p for p in prices if p < 6000]
print(with_vat, cheap, sum(prices), max(prices))

# Cuidado: asignar NO copia la lista
alias = prices
copy = prices.copy()
alias.append(1)
print(prices == alias, prices == copy)
