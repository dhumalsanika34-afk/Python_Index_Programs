# Program to display characters at even index numbers

string = input("Enter a string: ")

print("Characters at even index numbers:")

for i in range(0, len(string), 2):
    print(string[i])