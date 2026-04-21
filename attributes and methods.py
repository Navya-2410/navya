class BankAccount:
    def __init__(self,account_number,balance=0):
        self.account_number=account_number
        self.__balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"Deposited:{amount}")
    def withdraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdraw:{amount}")
        else:
            print("Insufficient balance")
    def get_balance(self):
        return self.__balance
a=input("enter your account_number:")
b=int(input("enter your amount:"))
c=int(input("enter amount to deposit:"))
d=int(input("enter amount to withdraw:"))
account=BankAccount(a,b)
print(account.account_number)
account.deposit(c)
print(account.get_balance())
account.withdraw(d)
print(account.get_balance())
