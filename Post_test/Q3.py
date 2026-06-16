from abc import ABC, abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def receipt(self):
        pass

class Gpay(payment):
    def pay(self):
        print("Paying via gpay")    
    def receipt(self):
        print("Receipt generated")

class Creditcard(payment):
    def pay(self):
        print("paying via credit card") 
    def receipt(self):
        print("receipt generated")          

g=Gpay()
g.pay()
g.receipt()

c=Creditcard()
c.pay()
c.receipt()

