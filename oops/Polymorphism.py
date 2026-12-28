class Boy :
    def talk(self):
        print("Hello, i am a boy")


class Student(Boy):
    def talk(self):
        print("Hello, i am a student")

class Brother(Boy):
    def talk(self):
        print("Hello, i am a brother")

b1 = Boy()
b1.talk() # Hello, i am a boy

s1 = Student()
s1.talk() # Hello, i am a student

b1 = Brother()
b1.talk() # Hello, i am a brother