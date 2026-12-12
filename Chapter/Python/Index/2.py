def sumofsquare(n):
    sum = 0
    for i in range(1, n + 1):
        sum += i ** 2
    return sum

n = int(input("Enter a number: "))
print("Sum of squares:", sumofsquare(n))