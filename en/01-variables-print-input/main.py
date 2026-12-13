# Lesson 1: variables, print and input

# A variable is a name that holds a value.
shop = "Skillshore Coffee"
price = 4500
open_now = True

# print() shows information. f-strings (f"...") insert variables with {}.
print("Welcome to", shop)
print(f"An espresso costs {price} pesos")
print(f"Open? {open_now}")

# sep and end change how it prints
print("Espresso", "Latte", "Cold Brew", sep=" | ", end=" <- menu\n")

# input() asks the user for data and ALWAYS returns text (str).
name = input("What is your name? ")
cups = int(input("How many coffees do you want? "))   # int() turns the text into a number

total = cups * price
print(f"Hi {name}, {cups} coffees cost {total} pesos.")
