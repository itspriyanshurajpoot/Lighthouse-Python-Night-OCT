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