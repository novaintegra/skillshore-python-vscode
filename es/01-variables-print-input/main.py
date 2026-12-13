# Lección 1: variables, print e input

# Una variable es un nombre que guarda un valor.
shop = "Skillshore Coffee"
price = 4500
open_now = True

# print() muestra información. Las f-strings (f"...") insertan variables con {}.
print("Bienvenido a", shop)
print(f"Un espresso cuesta {price} pesos")
print(f"¿Abierto? {open_now}")

# sep y end cambian cómo se imprime
print("Espresso", "Latte", "Cold Brew", sep=" | ", end=" <- menú\n")

# input() pide datos al usuario y SIEMPRE devuelve texto (str).
name = input("¿Cómo te llamas? ")
cups = int(input("¿Cuántos cafés quieres? "))   # int() convierte el texto en número

total = cups * price
print(f"Hola {name}, {cups} cafés son {total} pesos.")
