# List
# Built-in sequence data type in python
# It can store multiple value (Homogeneous or Heterogeneous)
# Mutable
# Dunamically sized array
# Ordered
# Allow dublicates
# Allow indexing

# Creating list
# using []
my_list1 = [1, 2, 3, 4, 5] # Homogeneous list

# using list() constructor
my_list2 = list((1, 2, "Hello", True)) # Heterogeneous list

print(my_list1, type(my_list1))
print(my_list2, type(my_list2))

# Nested list
l = ['A', True, 'Hello', [1, 2, [3, 4]], 5, 6, 7, 8]

# Indexing
print(l[3][2][1])
print(l[-5][-3])

# Slicing
print(l[3][1::]) # [2, [3, 4]]
print(l[3:6:1]) # [[1, 2, [3, 4]], 5, 6]

# Adding elements
# append(element) : It will add the element at the end of list
l1 = [1, 2, 3]
l1.append(4) # [1, 2, 3, 4]
print(l1)

# insert(index, element) # It will insert the element at given index
l1.insert(2, 20) # [1, 2, 20, 3, 4]
print(l1)

# extend(elements) : Add the elements at the end of list
l1.extend([10, 20, 30, 40]) # [1, 2, 20, 3, 4, 10, 20, 30, 40]
print(l1)

# Modify existing list
l = [1, 2, 3, 4]
# By using indexing
l[2] = 20
print(l) # [1, 2, 20, 4]

# By using slicing
l[1:3:] = 30, 40
print(l)

# Deleting the elements
l = [1, 2, 3, 4, 2, 1, 2]

# remove(element) : It will remove the first occurance of element, if the element is not present it will give the error
l.remove(2) # [1, 3, 4, 2, 1, 2]
print(l)

# pop(index) : It will delete the element present at given index and return it. If you don't mention the index it will delete the last element and return it.
value = l.pop(3) # [1, 3, 4, 1, 2]
print(value, l) # 2 [1, 3, 4, 1, 2]

# clear()
l.clear()
print(l) # []

del l
print(l)
