# Keywords : They are reserved words whose meaning are already defined by the python.

import keyword
print(keyword.kwlist) # It prints the list of keywords in python.
print(keyword.iskeyword('assertt')) # It checks whether a word is keyword or not.

# Identifiers : These are the names which help us to identify the objects (variables, classes, modules, functions etc).
# Rules :
# 1. We cannot use identifiers
# 2. We can only use (A-Z, a-z, 0-9, _)
# 3. We cannot use special characters except _.
# 4. We cannot use space in our identifiers
# 5. We can use digits in mid or last of identifiers

# Variable : It is an identifier which help us to refer a memory location. Or,  Variable is something which holds some value.
a = 20
name = "Rishi"

# Literals : The value assigned to a variable is called literals.

# Comments : These are the lines which are ignored by the python. We write comments for our own purpose.
# There are two types of comments:
# 1. Single line comment : #
# 2. Multi line comment : ("""    """), ('''     ''')

# Constant : These are the variables whose value cannot be changed after initialization.

# Data type: Data type help us to identify the type of data.
# There are 9 data types
# 1. Integer (int)
# 2. Float (float)
# 3. Complex (complex)
# 4. Dictionary (dict) 
# 5. Boolean (bool)
# 6. Set (set)
# 7. String (str)
# 8. List (list)
# 9. Tuple (tuple)

age = 30
salary = 30000.0
cmpNum = 3 + 5j
name = "ABC"
isPrime = False
my_list = [90, 89, "Hello", 4 + 9j]
my_tuple = (67, 89, 67, 55)
my_set = {1, True, 7, 5}
my_dict = {
    "name" : "XYZ",
    "age" : 23,
    "class" : 12,
    "courses" : ["SQL", "PowerBI", "Python"]
}

print(type(name)) # type() is basically used to determine the type of value

# Type convertion : The process in which we convert the data type of a value from one to another is called type conversion / type casting
# There are two types of type casting
# 1. Implicit : Automatically converted by the python
a = 20
b = 40.5

c = a + b
print(c, type(c))

# 2. Explicit : We have to convert the data type manually
name = "ABC"
age = 20

msg = "My name is " + name + " and age is " + str(age)
print(msg)

# There are 9 functions which are used in explicit type casting
# str(x) : convert x into string
# int(x) : convert x into integer
# float(x) : convert x into float 


# Question: Take two numbers from the user, add it and display it.


num1 = int(input("Enter the first number : "))
num2 = float(input("Enter the second number : "))

print(num1 + num2)