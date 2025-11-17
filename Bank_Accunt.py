class BalanceExcaption(Exception):
    pass


class BankAccunt:
    def __init__(self, InitialAmount, AccuntName):
        self.balance = InitialAmount
        self.name = AccuntName
        print(f"\nAccunt {self.name} created.\nBalance = {self.balance:.2f}")

    def getBalance(self):
        print(f"\nAccunt {self.name} balance={self.balance:.2f}")

    def deposite(self, amount):
        self.balance = self.balance + amount
        print(f"\nDeposit compelet. Accunt {self.name} balance = {self.balance}")

    # baresi kone bbine mitone mablagh bardare
    # def check

    def checkTransaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceExcaption(
                f"sorry accunt {self.name} only has balance of £{self.balance}"
            )

    def withdraw(self, amount):
        try:
            self.checkTransaction(amount)
            self.balance = self.balance - amount
            print("\nWithdrow is compeleting")
            self.getBalance()
        except BalanceExcaption as error:
            print(f"\nWithsrow is intrupted : {error}")
  
         
           