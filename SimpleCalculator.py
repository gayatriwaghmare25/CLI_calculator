# Simple CLI Calculator with Loop

print("Welcome to the Python Calculator!")
print("Operations available: +  -  *  /")

while True:

    num1 = float(input("\nEnter the first number: "))
    operator = input("Enter the operator (+, -, *, /): ")
    num2 = float(input("Enter the second number: "))


    if operator == '+':
        result = num1 + num2
        print(f"The result is: {result}")

    elif operator == '-':
        result = num1 - num2
        print(f"The result is: {result}")

    elif operator == '*':
        result = num1 * num2
        print(f"The result is: {result}")

    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
            print(f"The result is: {result}")
        else:
            print("Error: Division by zero is not allowed!")

    else:
        print("Invalid operator! Please use +, -, * or /")


    choice = input("\nDo you want to perform another operation? (yes/no): ")
    if choice.lower() != 'yes':
        print("Thank you for using the calculator. Goodbye!")
        break
