# Demonstration of global and nonlocal keywords

x = 10

def outer():
    y = 20

    def inner():
        global x
        nonlocal y

        x = 50
        y = 100

        print("Inside inner function:")
        print("Global variable x =", x)
        print("Nonlocal variable y =", y)

    inner()

    print("Inside outer function:")
    print("y =", y)

outer()

print("Outside function:")
print("Global variable x =", x)