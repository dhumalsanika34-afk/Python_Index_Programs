# Program to check first and last numbers of a list

def same_numbers(numbers):
    if numbers[0] == numbers[-1]:
        return True
    else:
        return False

# Accept list from user
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Result:", same_numbers(numbers))