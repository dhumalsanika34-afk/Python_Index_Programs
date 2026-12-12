# Program to remove vowels from a string

string = input("Enter a string: ")

result = ""

for ch in string:
    if ch not in "aeiouAEIOU":
        result = result + ch

print("String after removing vowels:", result)