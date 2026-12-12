def average():
    n = int(input("How many numbers do you want to enter? "))

    sum = 0

    for i in range(n):
        num = float(input("Enter a number: "))
        sum = sum + num

    avg = sum / n
    return avg

result = average()
print("Average is:", result)