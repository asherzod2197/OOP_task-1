class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Yetarli mablag‘ yo‘q")

    def show_balance(self):
        print(f"{self.owner} balans: {self.balance}$")


# Obyekt
acc = BankAccount("Ali", 1000)
acc.deposit(500)
acc.withdraw(200)
acc.show_balance()
