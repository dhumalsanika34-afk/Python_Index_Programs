def average():
    n = int(input("How many numbers do you want to enter? "))
    total = 0

    for i in range(n):
        num = float(input("Enter a number: "))
        total += num

    return total / n

print("Average =", average())