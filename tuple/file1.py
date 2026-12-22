# Tuple
# It is a sequence data type in python
# It can hold homogeneous or heterogeneous element
# Ordered
# Immutable
# Allow dublicates
# Faster than list
# Allow indexing


# Creating tuples
# Using ()
t1 = (1, 2, 3, 4, "Hello", True)

# Using tuple() constructor
t2 = tuple([1, 2, 3, 4, 5])

print(t1, type(t1))
print(t2, type(t2))

# Nested tuple
t3 = (1, 2, 3, 4, ("ABC", True, 34, (3 + 4j, 45.8), 43), 32)

# Indexing
print(t3[4][0]) # ABC
print(t3[4][3][1]) # 45.8

# Slicing
print(t3[4][1:3:1])

# Iterating through tuples
for element in t3:
    print(element, end=" ")


# Tuple immutibility
# t3[2] = 30
print()
# Tuple concatination
t1 = (1, 2, 3)
t2 = (4, 5, 6)

print(t1 + t2) # (1, 2, 3, 4, 5, 6)

# Repitation
print(t1 * 2)


# Packing
a = 10, 20, 30, 40, 50
print(a, type(a))

# Unpacking
b, c, d, e, f = a
print(b, c, d, e, f)

t = (1, 2,3, 2, 3, 2, 4, 5, 1)
print(t.count(2)) # 3
print(t.index(2, 2)) # 3


# Advantage of tuple
# 1. Fast as compare to list
# 2. Memory efficient
# 3. Hashable (key of dictionary or element of set)

