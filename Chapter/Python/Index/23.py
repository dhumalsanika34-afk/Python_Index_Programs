n = int(input("Enter the value of n: "))

print("Perfect numbers between 1 to", n, "are:")

for num in range(1, n + 1):
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum = sum + i

    if sum == num:
        print(num)