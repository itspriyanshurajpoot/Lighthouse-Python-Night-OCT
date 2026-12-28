class ParentA :
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Good morning!")

class ParentB :
    def displayMessage(self):
        print("Welcome to the OOPs")


class ChildA(ParentA) : # Single level, Single Inheritance
    def sayHello(self):
        print("Hello everyone...")


class ChildB(ChildA, ParentB): # Multiple Inheritance, Multilevel Inheritance
    pass

c1 = ChildB("ABC")
c1.displayMessage()
c1.greet()
