# Types of function
# 1. Built-in function : Function given by the python itself.
# eg : print(), type(), input(), int() etc
# Everyone can use that function

# 2. User defined function : They are written by the developer itself according to their requirements.
# Only owner of that function can use it.


# There are two part of function
# Function declaration
def greet():
    print("Good morning")


def countElement(collection, element):
    count = 0
    for value in collection:
        if value == element:
            count += 1

    return count


# Function calling
greet()
value = countElement([1, 2, 2, 2, 4, 3, 2], 2)
print(value)


# Types of function based on argunments
# 1. Positional argunment
def sum(a, b):
    print(a + b)

sum(2, 3)

# 2. Keyword argunment
def minus(a, b):
    print(a - b)

minus(b = 2, a = 3)

# 3. Defualt argunment
def multiply(a, b = 10):
    print(a * b)

multiply(2)

# 4. Arbitrary variable length argunment
def sumOfElement(*element) :
    sum = 0
    for value in element:
        sum += value

    print(sum)

sumOfElement(2, 3)

# 5. Arbitrary key-worded argunment
def keyWord(**a):
    print(type(a))
    for key in a:
        print(key, a[key])

keyWord(name="ABC", age=20)


# Nested function : A function inside another function is called nested function
def outer_function():
    print("I am outer function")

    def inner_function():
        print("I am inner function")

    inner_function()



outer_function()