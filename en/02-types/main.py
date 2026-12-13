# Lesson 2: data types
from decimal import Decimal

values = [42, 3.14, "Latte", True, None]
for v in values:
    print(f"{v!r:>8}  ->  {type(v).__name__}")   # type() tells the type

# Conversions
print(int("12") + 1, float("2.5") * 2, str(100) + " pesos", bool(0), bool("hola"))

# Operators
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)      # division, floor division, remainder, power

# Strings
text = "  Cold Brew  "
print(text.strip().upper(), text.strip().replace("Cold", "Iced"), len(text.strip()))
print("Latte"[0], "Latte"[-1], "Latte"[1:3])

# Binary floats are not exact. For money use Decimal.
print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))

# Comparisons and logic
age = 20
print(age >= 18 and age < 65, not (age > 30), age == 20)

# Check the type
print(isinstance(3, int), isinstance("3", int))
