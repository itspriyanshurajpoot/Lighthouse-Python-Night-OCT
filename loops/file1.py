l1 = [20, 10, 32, 43, 23, 54]

# for element in l1 :
#     if (element % 2 == 0):
#         print(element)

# name = "Shreya"
# for ch in name:
#     vowels = "aeiouAEIOU"

#     if (ch in vowels):
#         print(ch)

# range() : It is used to generate a sequence of numbers.
# for value in range(1, 1001, 1):
#     print(value, end=" ")

# while()
count = 0
# while(count <= 5):
#     print("Hello")
#     count += 1


l1 = [10, 20, 30, 31, 40]

# for element in l1:
#     if (element % 2 != 0):
#         break # It is used to break the loop
#     else:
#         print(element)

for element in l1:
    if (element % 2 != 0):
        continue # It is used to skip the iteration
    else:
        print(element)  


for element in l1:
    pass # If you don't have the body you can use pass keyword

