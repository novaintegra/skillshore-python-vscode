# Lección 7: funciones

def add_vat(price: float, rate: float = 0.19) -> float:
    """Devuelve el precio con IVA. `rate` es opcional."""
    return round(price * (1 + rate))

print(add_vat(4500), add_vat(4500, 0.05), add_vat(rate=0.10, price=1000))   # posicional, y por nombre

# *args: cantidad variable de valores
def total(*amounts):
    return sum(amounts)

# **kwargs: cantidad variable de pares nombre=valor
def describe(**fields):
    return ", ".join(f"{k}={v}" for k, v in fields.items())

print(total(1000, 2500, 4500), describe(name="Latte", price=6500))

# Una función puede recibir otra función
def apply_to_all(values, func):
    return [func(v) for v in values]

print(apply_to_all([4500, 6500], add_vat), apply_to_all([4500, 6500], lambda p: p - 500))   # lambda: función corta sin nombre

# Alcance: lo que se crea dentro de la función no existe afuera
def counter():
    count = 0
    count += 1
    return count

print(counter())

# Errores: try/except evita que el programa se caiga
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2), safe_divide(1, 0))

# Recursión: una función que se llama a sí misma
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

print(factorial(5))
