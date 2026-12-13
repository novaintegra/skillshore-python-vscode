# Lección 8: programación orientada a objetos (clases y métodos)

class Product:
    """Un producto de la tienda."""

    vat_rate = 0.19                      # atributo de clase: lo comparten todos los productos

    def __init__(self, name: str, price: float, stock: int = 0):
        self.name = name                 # atributos de instancia: cada objeto tiene los suyos
        self.price = price
        self.stock = stock

    def price_with_vat(self) -> float:   # método: una función que pertenece a la clase
        return round(self.price * (1 + self.vat_rate))

    def sell(self, quantity: int) -> None:
        if quantity > self.stock:
            raise ValueError(f"Stock insuficiente de {self.name}")
        self.stock -= quantity

    def __str__(self) -> str:            # cómo se muestra con print()
        return f"{self.name} (${self.price:,.0f}, stock {self.stock})"

    @classmethod
    def from_text(cls, text: str) -> "Product":    # constructor alternativo
        name, price, stock = text.split(";")
        return cls(name, float(price), int(stock))

    @staticmethod
    def is_valid_price(price: float) -> bool:      # no usa ni self ni cls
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
