def outer_function(a, b):

    def inner_function():
        return a + b

    result = inner_function()
    result = result + 5

    return result

answer = outer_function(10, 20)

print("Final Addition is:", answer)