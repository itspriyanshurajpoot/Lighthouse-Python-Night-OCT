try:
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))

    print(num1 / num2)

    l1 = [0, 1, 4, 1, 6]
    l1[1] # IndexError

except ValueError:
    print("We cannot convert the input into integer")


except ZeroDivisionError :
    print("We cannot divide a number with zero")

except Exception:
    print("Something went wrong")

else:
    print("Else block...")

finally :
    print("I am finally block")


print("Hello")