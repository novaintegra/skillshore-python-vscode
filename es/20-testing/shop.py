# Código que vamos a probar

def add_vat(price: float, rate: float = 0.19) -> float:
    if price < 0:
        raise ValueError("price cannot be negative")
    return round(price * (1 + rate))


def apply_discount(price: float, percent: float) -> float:
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return price * (1 - percent / 100)


class Cart:
    def __init__(self):
        self.items: list[tuple[str, float, int]] = []

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.items.append((name, price, quantity))

    def total(self) -> float:
        return sum(price * quantity for _, price, quantity in self.items)
