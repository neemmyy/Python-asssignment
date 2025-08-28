# Simple Calculator Program
# This program takes 2 numbers and an operation from the user

# ask the user for numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# ask for the operation
operation = input("Enter operation (+, -, *, /): ")

# check what operation to do
if operation == "+":
    result = num1 + num2
    print(num1, "+", num2, "=", result)

elif operation == "-":
    result = num1 - num2
    print(num1, "-", num2, "=", result)

elif operation == "*":
    result = num1 * num2
    print(num1, "*", num2, "=", result)

elif operation == "/":
    if num2 != 0:   # avoid dividing by zero
        result = num1 / num2
        print(num1, "/", num2, "=", result)
    else:
        print("Error: Cannot divide by zero")

else:
    print("Invalid operation entered")
