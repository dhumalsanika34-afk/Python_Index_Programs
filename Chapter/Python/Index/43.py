class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, name, balance):
        self.accounts[name] = balance
        print("Account created successfully!")

    def deposit(self, name, amount):
        if name in self.accounts:
            self.accounts[name] += amount
            print("Amount deposited successfully!")
        else:
            print("Account not found!")

    def withdraw(self, name, amount):
        if name in self.accounts:
            if self.accounts[name] >= amount:
                self.accounts[name] -= amount
                print("Amount withdrawn successfully!")
            else:
                print("Insufficient balance!")
        else:
            print("Account not found!")

    def display_balance(self, name):
        if name in self.accounts:
            print("Account Holder:", name)
            print("Balance:", self.accounts[name])
        else:
            print("Account not found!")


b = Bank()

b.create_account("Rahul", 5000)
b.deposit("Rahul", 2000)
b.withdraw("Rahul", 1000)
b.display_balance("Rahul")