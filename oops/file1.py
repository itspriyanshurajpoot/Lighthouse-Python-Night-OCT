class Student :
    # Constructor : It is a special type of function which automatically calls at the time of object creation.
    # It is mainly used for initializing the instance variable
    def __init__(self, name1, age1, gender1, bg):
        self.name = name1
        self.age = age1
        self.gender = gender1
        self.bloodGroup = bg

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}, Gender is {self.gender}, BloodGroup is {self.bloodGroup}"

    @classmethod
    def initializeClassProperty(cls):
        cls.collegeName = "DY Patil"

    @classmethod
    def displayClassProperty(cls):
        print(f"College name is {cls.collegeName}")


std1 = Student("Rishi", 20, 'Male', 'A+')
print(std1)

std2 = Student('Mani', 21, 'Male', 'O+')
print(std2)

Student.initializeClassProperty()
Student.displayClassProperty()
std1.displayClassProperty()
std2.displayClassProperty()