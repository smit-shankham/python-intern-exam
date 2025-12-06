class BankAccount:

    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance = self.balance -  amount
            return True
        return False

    def get_balance(self):
        return self.balance 
    

account1 = BankAccount("123456789", 1000)
print("Account Number:", account1.account_number)
print("Initial Balance:", account1.get_balance())
account1.deposit(500)
print("Balance after deposit of 500:", account1.get_balance())
account1.withdraw(200)
print("Balance after withdrawal of 200:", account1.get_balance())