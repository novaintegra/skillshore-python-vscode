# Este programa tiene un error a propósito. Encuéntralo con el depurador de VS Code.

def average(values):
    total = 0
    for v in values:
        total += v
    return total / len(values) - 1        # ← ¿qué está mal aquí?


def discount(price, percent):
    return price - price * percent / 10   # ← y aquí


print(average([10, 20, 30]))              # esperado: 20.0
print(discount(1000, 10))                 # esperado: 900.0
