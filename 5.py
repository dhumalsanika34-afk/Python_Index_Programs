# Demonstration of Lambda Function

# Lambda function to add two numbers
add = lambda a, b: a + b

# Taking input from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Calling the lambda function
result = add(num1, num2)

print("Sum =", result)