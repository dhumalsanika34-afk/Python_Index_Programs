# List Comprehension
list1 = [x for x in range(1, 6)]
print("List Comprehension:", list1)

# Tuple Comprehension
tuple1 = tuple(x for x in range(1, 6))
print("Tuple Comprehension:", tuple1)

# Set Comprehension
set1 = {x for x in range(1, 6)}
print("Set Comprehension:", set1)

# Dictionary Comprehension
dict1 = {x: x*x for x in range(1, 6)}
print("Dictionary Comprehension:", dict1)