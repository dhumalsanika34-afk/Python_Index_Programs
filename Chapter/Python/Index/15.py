def same_numbers(numbers):
    if numbers[0] == numbers[-1]:
        return True
    else:
        return False

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Result:", same_numbers(numbers))