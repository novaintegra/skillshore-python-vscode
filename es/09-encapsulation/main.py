# Lección 9: encapsulación
# Python no bloquea el acceso: usa convenciones y propiedades para proteger los datos.

class Account:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner               # público
        self._balance = balance          # un guion bajo: "uso interno, no lo toques"
        self.__pin = "1234"              # dos guiones bajos: Python cambia el nombre (name mangling)

    @property
    def balance(self) -> float:          # se lee como atributo: account.balance
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._balance = value

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("El monto debe ser positivo")
        self._balance += amount

    def check_pin(self, pin: str) -> bool:
        return pin == self.__pin


account = Account("Ana", 1000)
account.deposit(500)
print(account.balance)

try:
    account.balance = -50
except ValueError as error:
    print("Rechazado:", error)

print(account.check_pin("0000"), account.check_pin("1234"))

# Se puede ver, pero no es buena práctica
print(account._balance)
try:
    print(account.__pin)
except AttributeError:
    print("__pin no existe con ese nombre; Python lo renombró a _Account__pin")
