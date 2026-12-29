class AgeNegative(Exception):
    pass


try:
    age = int(input("Enter your age : "))

    if age < 0:
        raise AgeNegative("Age cannot be negative")

    print("Age is correct...")

except AgeNegative as e:
    print(f"{e}")

# We have a list
# l = [1, 2, 3, 4]
# I want to append an element in the list
# element = 4, if i try to append 4, then it will give me a exception called ElementExistException