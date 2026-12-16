class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.__balance=balance
    def deposit(self,amount):
        if amount<=0:
            raise ValueError("Deposit must be positivre")
        self.__balance += amount
    def withdraw(self,amount):
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
    @property
    def balance(self):
        return self.__balance
account = BankAccount("Alice",100)
print(account.owner)
print(account.balance)
account.deposit(50)
print(account.balance)
account.withdraw(30)
print(account.balance)
print(account._BankAccount__balance)