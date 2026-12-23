# Dictionary : 
# It is a data type in python which store element in key value pair
# Ordered
# Mutable
# Doesn't allow dublicate key
# Homogeneous or Heterogeneous

# Creating dictionary
# Using {}
student_details = {
    "name" : "Rishi",
    "age" : 30,
    "course" : ['SQL', 'Python', 'PowerBI'],
    "address" : {
        "city" : "Pune",
        "state" : "Maharashtra"
    }
}


# Using dict()
employee_detail = dict(name="Rishi", age=30, courses=['SQL', 'Python', 'PowerBI', 'Excel'])


print(student_details, type(student_details))
print(employee_detail, type(employee_detail))

# Accessing element in dictionary
print(student_details['age'])
print(student_details['course'][1])
print(student_details['address']['city'])

student_details = {
    "name" : "Rishi",
    "age" : 30,
    "course" : ['SQL', 'Python', 'PowerBI'],
    "address" : {
        "city" : "Pune",
        "state" : "Maharashtra"
    }
}

# Iterating on dictionary
for a in student_details:
    print(a, student_details[a])

# Adding or updating dictionary

# If the key is already present, then it will update the value of that key
student_details["age"] = 40
print(student_details)

# If the key is not present, then it will add a new key value pair
student_details['gender'] = 'Male'
print(student_details)

# Removing element in a dictionary
# 1. pop(key) : It will delete the key-value and return the value only.
value = student_details.pop('age')
print(value, student_details)

# 2. popitem() : it will delete the last inserted key and return both key and value
key, value = student_details.popitem()
print(key, value, student_details)

# 3. clear() : It will delete all items in a dictionary
student_details.clear()
print(student_details)

# 4. del   
del student_details
print(student_details)
