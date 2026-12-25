name = "Rishi"

def outer_function():
    name = "Mani"
    print(name)

    def inner_function():
        name = "Arpit"
        print(name)

    inner_function()

print(name)
outer_function()