# String : 
# It is in-built class in python, which help us to handle set of characters
# It is immutable

# Way of creating string
# Using ("")
name1 = "ABC"
print(type(name1))

# Using ('')
name2 = 'ABC'
print(type(name2))

# Using ("""  """)
name3 = """
This is a multi line comment
"""
print(type(name3))

# Using ('''  ''')
name4 = '''
This is a multi line comment
'''
print(type(name4))

# Indexing
institute = "SEED Infotech"
print(institute[3]) # D
print(institute[-10]) # D

print(institute[-1]) # h
print(institute[12]) # h

# Slicing
print(institute[::]) # SEED Infotech
print(institute[:4:]) # SEED 
print(institute[::-1]) # hcetofnI DEES

# Iterating
institute = "SEED Infotech"

# I want to find the count of vowels in institute name
count = 0
for element in institute :
    vowels = "aeiouAEIOU"

    if (element in vowels):
        count += 1

print(count)

# Compare two string :
# is (Identity operator)
# == (comparison operator)
s1 = "ABC"
s2 = "ABC"

print(s1 is s2) # True
print(s1 == s2) # True

# String repitition
s3 = "MNO "
print(s3 * 3) # MNOMNOMNO

# Membership
s4 = "Hello Everyone"
print("Hello" in s4) # True

# Escape sequences
# \n, \t, \', \"
print("Hello\nWorld")
print("Hello\tWorld")
print("\"Hello\" \"World\"") # "Hello" "World"
print('Hello \'World\'')

# String formatting
name = "Rishi"
age = 20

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

# Built-in String function
institute = "SEED Infotech"
print(institute.capitalize()) # Seed infotech
print(institute.title()) # Seed Infotech
print(institute.lower()) # seed infotech
print(institute.upper()) # SEED INFOTECH
print(institute.count('E'))  # 2
print(institute.index('o'))  # 8
print(len(institute)) # 13
