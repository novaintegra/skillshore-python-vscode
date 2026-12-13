# Lección 2: tipos de datos
from decimal import Decimal

values = [42, 3.14, "Latte", True, None]
for v in values:
    print(f"{v!r:>8}  ->  {type(v).__name__}")   # type() dice el tipo

# Conversiones
print(int("12") + 1, float("2.5") * 2, str(100) + " pesos", bool(0), bool("hola"))

# Operadores
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)      # división, división entera, residuo, potencia

# Textos
text = "  Cold Brew  "
print(text.strip().upper(), text.strip().replace("Cold", "Iced"), len(text.strip()))
print("Latte"[0], "Latte"[-1], "Latte"[1:3])

# Los decimales binarios no son exactos. Para dinero usa Decimal.
print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))

# Comparaciones y lógica
age = 20
print(age >= 18 and age < 65, not (age > 30), age == 20)

# Comprobar el tipo
print(isinstance(3, int), isinstance("3", int))
