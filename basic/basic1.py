# String formatting

name = "ABC"
age = 20

# My name is ABC and age is 20
# Comma
print("My name is", name, "and age is", age)

# Concatination
print("My name is " + name + " and age is " + str(age))

# % formatting
print("My name is %s and age is %d"%(name, age))

# str.format()
print("My name is {} and age is {}".format(name, age))

# f-string
print(f"My name is {name} and age is {age}")

# Operators : There are six type of operators in python
# 1. Arithmatic operators : +, -, *, /, //, %, **
a = 10
b = 4

print(a + b) # 14
print(a - b) # 6
print(a * b) # 40
print(a / b) # 2.5
print(a // b) # 2
print(a % b) # 2
print(a ** b) # 10000

# Assignment operator : =, +=, -=, *=, /=, //=, %=, **=
# Conditional/Comparision operator : ==, >, >=, <, <=, !=
a = 20
b = 10

print(a == b) # False
print(a != b) # True
print(a > b) # True
print(a >= b) # True
print(a < b) # False
print(a <= b) # False

# Logical operator : and, or, not
# Identity operator : (is, is not)
# Mutable : We can change the value of object after creation
l1 = [1, 2, 3]
l2 = [1, 2, 3]

print(l1 is l2) # False
print(l1 is not l2) # True

# Immutable : We cannot change the value of the object after creation. If we try to change the value, a new object gets created and the reference refers the new object
t1 = (1, 2, 3)
t2 = (1, 2, 3)

print(t1 is t2)
print(t1 is not t2)

# Membership operator : (in, not in)
l1 = [40, "ABC", 100]
a = 100

print(a in l1) # True
print(a not in l1) # False

# Bitwise
print(9 & 15) # 9
print(9 | 15) # 15
print(9 ^ 15) # 6 
print(11 >> 2) # 2
print(11 << 2) # 44
