def prime_factors(n):
    i = 2

    while i <= n:
        if n % i == 0:
            print(i, end=" ")
            n = n // i
        else:
            i = i + 1

num = int(input("Enter a number: "))

if num <= 1:
    print("Enter a number greater than 1")
else:
    print("Prime factors are:")
    prime_factors(num)