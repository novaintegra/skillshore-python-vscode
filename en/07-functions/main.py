# Lesson 7: functions

def add_vat(price: float, rate: float = 0.19) -> float:
    """Return the price with VAT. `rate` is optional."""
    return round(price * (1 + rate))

print(add_vat(4500), add_vat(4500, 0.05), add_vat(rate=0.10, price=1000))   # positional, and by name

# *args: a variable number of values
def total(*amounts):
    return sum(amounts)

# **kwargs: a variable number of name=value pairs
def describe(**fields):
    return ", ".join(f"{k}={v}" for k, v in fields.items())

print(total(1000, 2500, 4500), describe(name="Latte", price=6500))

# A function can receive another function
def apply_to_all(values, func):
    return [func(v) for v in values]

print(apply_to_all([4500, 6500], add_vat), apply_to_all([4500, 6500], lambda p: p - 500))   # lambda: short unnamed function

# Scope: what is created inside a function does not exist outside
def counter():
    count = 0
    count += 1
    return count

print(counter())

# Errors: try/except stops the program from crashing
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2), safe_divide(1, 0))

# Recursion: a function that calls itself
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

print(factorial(5))
