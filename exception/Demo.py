class ElementAlreadyExist(Exception):
    pass
try:
    l = [1, 2, 3, 4, 5]
    element = int(input("Enter the element : "))
    if element in l:
        raise ElementAlreadyExist("Element already exists in list")
    l.append(element)
    print(l)
except ElementAlreadyExist as e:
    print(f"{e}")