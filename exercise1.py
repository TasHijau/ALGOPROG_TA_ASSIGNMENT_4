class BankAccount():
    def __init__(self, initial_amount = 0.0):
        if initial_amount >= 0:
            self._balance = initial_amount
        else:
            print("Initial amount cannot be negative. Balance will be set to 0.0")
            self._balance = 0.0
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited: {amount:.2f}")
            self.check_balance()
        else:
            print("Deposit amount must be positive.")
    
    def withdraw(self, amount):
        if amount <=0:
            print("Withdrawal amount must be positive.")
        elif amount > self._balance:
            print("Error: Insufficient funds")
        else:
            self._balance -= amount
            print(f"Withdrew {amount:.2f}")
            self.check_balance()
    
    def check_balance(self):
        print(f"Current balance: {self._balance:.2f}")

my_account = BankAccount(100)
my_account.check_balance()
my_account.deposit(23)
my_account.withdraw(73)
my_account.withdraw(100.00)
my_account.withdraw(10.00)

my_account.check_balance()

'''
Answer to questions:
1. The OOP concept shown is encapsulation.
2. Balance is kept private to prevent errors and maintain flexibility.
3. I could add a new method to the BankAccount class that calculates interest.
'''