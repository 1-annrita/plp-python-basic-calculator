# 🎉 Welcome to the Fun Calculator! 🎉
# Add, subtract, multiply, and divide two numbers like a boss! 😎
# Ask the user to input two numbers and a mathematical operation
# Perform the operation based on the user's input and print the result.

num1 = float(input("Enter the first number: "))

num2 = float(input("Enter the second number: "))

operation = input("Enter an operation (+, -, *, /): ")

if operation == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is {result}.")

elif operation == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is {result}.")

elif operation == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is {result}.")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is {result}.")
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid operation. Please enter one of +, -, *, /.")