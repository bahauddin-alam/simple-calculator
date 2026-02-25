num1 = float(input("Enter your first number: "))
operation = input("Enter your operator (+, -, *, /): ")
num2 = float(input("Enter your second number: "))

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 == 0:
        print("Error: Can't divide by zero!")
    else:
        result = num1 / num2
else:
    print("Invalid operator entered!")

print(f"{num1} {operation} {num2} = {result}")
