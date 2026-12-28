class Boy :
    def __init__(self, name1, age1, aNumber):
        self.name = name1
        self.age = age1
        self.gender = 'Male'
        self.__aNumber = aNumber

    def getAadharNumber(self):
        return self.__aNumber

    def setAadharNumber(self, aNumber):
        self.__aNumber = aNumber

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age} and Gender is {self.gender}"

class Student(Boy):
    def __init__(self, name, age, aNumber, student_id):
        super().__init__(name, age, aNumber)
        self.student_id = student_id

    def __str__(self):
            return f"Name is {self.name}, Age is {self.age}, Gender is {self.gender} and Student id is {self.student_id}"
s1 = Student("Rishi", 21, 2163129, 101)
print(s1)


