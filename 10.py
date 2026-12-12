import threading
import time

# Shared variable
counter = 0

# Creating a lock
lock = threading.Lock()

def increment():
    global counter

    for i in range(100000):
        with lock:
            counter += 1

# Creating two threads
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

# Starting threads
t1.start()
t2.start()

# Waiting for threads to finish
t1.join()
t2.join()

print("Final counter value:", counter)