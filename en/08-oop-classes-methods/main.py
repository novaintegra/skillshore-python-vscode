# Lesson 8: object-oriented programming (classes and methods)

class Product:
    """A shop product."""

    vat_rate = 0.19                      # class attribute: shared by all products

    def __init__(self, name: str, price: float, stock: int = 0):
        self.name = name                 # instance attributes: each object has its own
        self.price = price
        self.stock = stock

    def price_with_vat(self) -> float:   # method: a function that belongs to the class
        return round(self.price * (1 + self.vat_rate))

    def sell(self, quantity: int) -> None:
        if quantity > self.stock:
            raise ValueError(f"Not enough stock of {self.name}")
        self.stock -= quantity

    def __str__(self) -> str:            # how it is shown by print()
        return f"{self.name} (${self.price:,.0f}, stock {self.stock})"

    @classmethod
    def from_text(cls, text: str) -> "Product":    # alternative constructor
        name, price, stock = text.split(";")
        return cls(name, float(price), int(stock))

    @staticmethod
    def is_valid_price(price: float) -> bool:      # uses neither self nor cls
        return price >= 0


latte = Product("Latte", 6500, 80)
mug = Product.from_text("Mug;25000;15")

print(latte)
print(mug.price_with_vat())
latte.sell(5)
print(latte.stock)

try:
    mug.sell(100)
except ValueError as error:
    print("Error:", error)

print(Product.is_valid_price(-1))
print(isinstance(latte, Product), type(latte).__name__)
