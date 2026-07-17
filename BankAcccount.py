#Object Oriented Programming
class BankAccount():
    def __init__(self,owner_name,balance):
        self.owner_name=owner_name
        self.balance=balance
    def show_balance(self):
        print(f"Your current balance is: {self.balance}")
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
        else:
            print('Insufficient Funds')
my_bank_account=BankAccount("Nurlan Yusifov",1000)
my_bank_account.deposit(1300)

my_bank_account.show_balance()
    