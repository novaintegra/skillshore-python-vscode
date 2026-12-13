# This program has a deliberate bug. Find it with the VS Code debugger.

def average(values):
    total = 0
    for v in values:
        total += v
    return total / len(values) - 1        # ← what is wrong here?


def discount(price, percent):
    return price - price * percent / 10   # ← and here


print(average([10, 20, 30]))              # expected: 20.0
print(discount(1000, 10))                 # expected: 900.0
