# Set :
# It is a data type in python 
# It can store multiple elements (Homogeneous or Heterogeneous)
# Doesn't allow indexing
# Doesn't allow dublicate
# Unordered
# Mutable


# Creating set
# Using {}
s1 = {1, 2, 3, 4, "Hello", (1, 2, 3), 30, 10, 20}

# Using set() constructor
s2 = set([ 2,3 , 4, 5, "Hello"])

print(s1, type(s1))
print(s2, type(s2))

# Adding elements
# 1. add(element)
s2.add(True)
print(s2)

# 2. update(elements)
s2.update([23, 23, 34, 23])
print(s2)

# Deleting elements from a set
# 1. remove(element) # It will delete the element if the element is present, if the element is not present it will raise a KeyError
# s2.remove(30)
print(s2)

# 2. discard(element) : It will delete the element if it is present in the set, otherwise it will do nothing
s2.discard(30)
print(s2)

# 3. pop() : It will delete an arbitrary element, and return it back
value = s2.pop()
print(value, s2)

# 4. clear() : It will clear the complete set
s2.clear()
print(s2)

# Access the element
s = {1, 2, 3, "Hello", "ABC", True, 3 + 5j}
for element in s :
    print(element)

if 10 in s:
    print("Present")

else :
    print("Not present")

# Operation on set
A = {1, 2,3 , 4}
B = {4, 5, 6, 1}

# Union
print(A | B) # {1, 2, 3, 4, 5, 6}
A.union(B)

# Intersection
print(A & B) # {1, 4}
A.intersection(B)

# Difference
print(A - B) # {2, 3}
A.difference(B)

# Symmetric difference
print(A ^ B) # {2, 3, 5, 6}
A.symmetric_difference(B)


C = {1, 2}
print(C.issubset(A)) # True
print(A.issuperset(C)) # True

D = {1, 5}
print(D.issubset(A)) # False

E = {6, 7}
print(A.isdisjoint(E)) # True

# Frozen set
# It is immutable set
frozenset_E = frozenset(E)