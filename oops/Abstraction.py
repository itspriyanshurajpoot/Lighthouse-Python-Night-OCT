from abc import ABC, abstractmethod

class PayementGateway(ABC) :

    @abstractmethod
    def doPayment(self):
        pass



class UPIPayementGateway(PayementGateway):
    def doPayment(self):
        print("I am UPI payement gateway")

ug = UPIPayementGateway()
ug.doPayment()

# class CardPayementGateway(PayementGateway):
#     def doPayment(self):
#         print("I am card payement gateway")