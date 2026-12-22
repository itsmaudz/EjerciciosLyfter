class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount


class SavingsAccount(BankAccount):
    def __init__(self, balance, min_balance):
        super().__init__(balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if self.balance - amount < self.min_balance:
            raise ValueError("Withdrawal would go below minimum balance")

        self.balance -= amount


def main():
    account = BankAccount(1000)

    account.deposit(500)
    account.withdraw(200)

    print("Bank account balance:", account.balance)

    savings = SavingsAccount(1000, 300)

    savings.deposit(500)
    savings.withdraw(400)

    print("Savings account balance:", savings.balance)


if __name__ == "__main__":
    main()
