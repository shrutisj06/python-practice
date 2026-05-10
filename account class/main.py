class Account:
    def __init__(self,amount):
        self.amount=amount

    def credit(self,amount):
        self.amount +=amount
        print("the money credit in the account is : ",self.amount)

    def debit(self, cash):
        if cash <= self.amount:
            self.amount -= cash
            print("The money debited is:", cash)
        else:
            print("Insufficient funds. Debit operation failed.")
    def get_balance(self):

        print("the balance anount is",self.amount)
person1= Account(50000)
person1.credit(5000)
person1.debit(2000)
person1.get_balance()

person2=Account(3000)
person2.credit(5000)
person2.debit(10000)
person2.get_balance()

