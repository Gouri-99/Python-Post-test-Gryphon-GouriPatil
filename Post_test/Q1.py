class BankAccount:
    __balance =10000

    def deposit(self,amount):
        self.__balance += amount
        print(f"Balance after deposit:{self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient")
        else:
            self.__balance -= amount

    def get_balance(self):
        print(f"Current balance : {self.__balance}")

b1= BankAccount()
b1.deposit(500)        
b1.withdraw(200)
b1.get_balance()

b2= BankAccount()
b2.deposit(1000)
b2.withdraw(899)
b2.get_balance()