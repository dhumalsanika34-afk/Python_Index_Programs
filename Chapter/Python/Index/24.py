import threading
import time
import math

def square(n):
    print("Square of", n, "is:", n * n)

def factorial(n):
    print("Factorial of", n, "is:", math.factorial(n))

num = int(input("Enter a number: "))

start = time.time()

t1 = threading.Thread(target=square, args=(num,))
t2 = threading.Thread(target=factorial, args=(num,))

t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()

print("Total execution time:", end - start, "seconds")