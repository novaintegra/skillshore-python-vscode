# Lección 6: tuplas (ordenadas e inmutables)
from collections import namedtuple

point = (4.65, -74.05)        # latitud, longitud de Bogotá
print(point[0], len(point))

try:
    point[0] = 5              # las tuplas no se pueden modificar
except TypeError as error:
    print("TypeError:", error)

# Desempaquetar
lat, lon = point
first, *rest = ("Espresso", "Latte", "Mocha")
print(lat, lon, first, rest)

# Intercambiar valores sin variable temporal
a, b = 1, 2
a, b = b, a
print(a, b)

# Una función puede devolver varios valores: en realidad devuelve una tupla
def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, average = stats([4500, 6500, 7000])
print(low, high, round(average, 1))

# Tupla con nombres: más legible que un índice
Product = namedtuple("Product", ["name", "price"])
latte = Product("Latte", 6500)
print(latte.name, latte.price, latte)

# Como son inmutables, sirven de clave en un diccionario
stock = {("Bogotá", "Latte"): 12, ("Cali", "Latte"): 7}
print(stock[("Cali", "Latte")])
