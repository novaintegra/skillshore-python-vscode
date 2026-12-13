# Lección 10: herencia y polimorfismo

class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def label(self) -> str:
        return f"{self.name}: ${self.price:,.0f}"

    def prep_time(self) -> int:
        return 0


class Drink(Product):                         # Drink hereda de Product
    def __init__(self, name: str, price: float, size_ml: int):
        super().__init__(name, price)         # reutiliza el __init__ de la clase base
        self.size_ml = size_ml

    def label(self) -> str:                   # sobrescribe el método
        return f"{super().label()} ({self.size_ml} ml)"

    def prep_time(self) -> int:
        return 3


class Food(Product):
    def __init__(self, name: str, price: float, vegetarian: bool = False):
        super().__init__(name, price)
        self.vegetarian = vegetarian

    def label(self) -> str:
        return f"{super().label()} {'(vegetarian)' if self.vegetarian else ''}".strip()

    def prep_time(self) -> int:
        return 5


menu = [Drink("Latte", 6500, 350), Food("Brownie", 5500, True), Product("Mug", 25000)]

# Polimorfismo: el mismo método, resultados distintos según la clase
for item in menu:
    print(item.label(), "-", item.prep_time(), "min")

print(isinstance(menu[0], Drink), isinstance(menu[0], Product), isinstance(menu[2], Drink))
print(Drink.__mro__[1].__name__)             # orden de búsqueda de métodos


# Composición: "tiene un" en lugar de "es un"
class Order:
    def __init__(self):
        self.items: list[Product] = []

    def add(self, product: Product) -> None:
        self.items.append(product)

    def total(self) -> float:
        return sum(p.price for p in self.items)


order = Order()
for item in menu[:2]:
    order.add(item)
print(order.total())
