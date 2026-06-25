class Account:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def display(self):
            print("Account Holder",self.name)
            print("Amount",self.balance)

class SavingsAccount(Account):
    def interest(self):
        interest_account = self.balance * 0.05
        print("Interest Amount",interest_account)

class CurrentAccount(Account):
    def overdraft(self):
        print("Overdraft facility available")

s = SavingsAccount("Krisha" , 500000)
c = CurrentAccount("Honey" , 600000)

print("Saving Account")
s.display()
s.interest()

print("Current Account")
c.display()
c.overdraft()
