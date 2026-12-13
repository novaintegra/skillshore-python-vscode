# Lesson 9: encapsulation
# Python does not block access: it uses conventions and properties to protect data.

class Account:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner               # public
        self._balance = balance          # one underscore: "internal use, do not touch"
        self.__pin = "1234"              # two underscores: Python renames it (name mangling)

    @property
    def balance(self) -> float:          # read like an attribute: account.balance
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("The balance cannot be negative")
        self._balance = value

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("The amount must be positive")
        self._balance += amount

    def check_pin(self, pin: str) -> bool:
        return pin == self.__pin


account = Account("Ana", 1000)
account.deposit(500)
print(account.balance)

try:
    account.balance = -50
except ValueError as error:
    print("Rejected:", error)

print(account.check_pin("0000"), account.check_pin("1234"))

# You can see it, but it is not good practice
print(account._balance)
try:
    print(account.__pin)
except AttributeError:
    print("__pin does not exist under that name; Python renamed it to _Account__pin")
