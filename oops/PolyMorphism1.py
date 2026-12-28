class PayementGateway :
    def doPayement(self):
        print("I am a payement gateway")



class UPIPayementGateway(PayementGateway):
    def doPayement(self):
        print("I am a UPI payement gateway")

p1 = PayementGateway()
p1.doPayement()
u1 = UPIPayementGateway()
u1.doPayement()