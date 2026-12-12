numbers = [10, 25, 5, 40, 15, 30]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest item is:", largest)
