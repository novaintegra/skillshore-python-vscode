# Lesson 6: tuples (ordered and immutable)
from collections import namedtuple

point = (4.65, -74.05)        # latitude, longitude of Bogotá
print(point[0], len(point))

try:
    point[0] = 5              # tuples cannot be changed
except TypeError as error:
    print("TypeError:", error)

# Unpacking
lat, lon = point
first, *rest = ("Espresso", "Latte", "Mocha")
print(lat, lon, first, rest)

# Swap values without a temporary variable
a, b = 1, 2
a, b = b, a
print(a, b)

# A function can return several values: it really returns a tuple
def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, average = stats([4500, 6500, 7000])
print(low, high, round(average, 1))

# Named tuple: more readable than an index
Product = namedtuple("Product", ["name", "price"])
latte = Product("Latte", 6500)
print(latte.name, latte.price, latte)

# Being immutable, they can be dictionary keys
stock = {("Bogotá", "Latte"): 12, ("Cali", "Latte"): 7}
print(stock[("Cali", "Latte")])
