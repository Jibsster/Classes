

class Car:
    def __init__(self,make,model,colour):
        self.make = make
        self.model = model
        self.colour = colour
Car("Bmw","M4 competition","Matt black")

class BankAccount:
    def __init__(self,ownerName):
        self.ownerName = ownerName
        self.Balance = 36545

    def deposit(self,amount):
        self.Balance += amount
        print(f"Deposited £{amount}")

    def withdraw(self,amount):
        if self.Balance < amount:
            print("Insufficient funds")
        else:
            self.Balance -= amount
            print(f"Withdraw £{amount}")

    def showbalance(self):
        print(f"Balance: {self.Balance}")

acc = BankAccount("Jibraan")
acc.showbalance()

class SavingsAccount(BankAccount):
    def __init__(self,ownerName,interestRate):
        super().__init__(ownerName)
        self.interestRate = interestRate

    def AddInterest(self):
        interest = self.Balance * self.interestRate /100
        self.Balance += interest

acc = SavingsAccount("Zayne",11)
acc.showbalance()
acc.AddInterest()
acc.showbalance()







