class BankAccount:
    def __init__(self,account_number, balance):
        self.account_number = account_number
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        return self.balance
    def withdraw(self,amount):
        self.balance -= amount
        if self.balance <= 0:
            print ("You don't have enough funds")
        else:
            print ("You have withdrawn")
    def get_balance(self):
        return self.balance
BA1 = BankAccount("23085782587134", 1000)
BA1.deposit(100)
print(BA1.get_balance())
BA1.withdraw(500)
print(BA1.get_balance())