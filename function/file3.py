def outer_function():
    print("I am outer function")

    def inner_function():
        print("I am inner function")

    return inner_function

# inner = outer_function()
# inner()

def power(base):
    def expo(exponent):
        return base ** exponent

    return expo

expo1 = power(2) # base -> 2
expo2 = power(3) # base -> 3

print(expo1(3)) # 8
print(expo2(3)) # 27


# Lambda
def sum(a, b):
    return a + b

value = sum(1, 2) # 3

sum1 = lambda a, b: a + b
sum1(1, 2) # 3
