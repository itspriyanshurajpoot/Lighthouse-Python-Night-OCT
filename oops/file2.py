class Boy:
    def __init__(self, name, age, gf):
        self.name = name
        self.age = age
        self.gender = "Male"
        self.__gf = gf

    def setGf(self, name):
        self.__gf = name

    def getGf(self, name):
        if name == 'Rishi':
            return self.__gf

b1 = Boy("Rishi", 20, "ABC")
print(b1.name)
print(b1.getGf('Rishi'))
b1.setGf('PQR')
print(b1.getGf('Rishi'))

