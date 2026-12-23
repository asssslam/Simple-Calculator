try:
    first_number = float(input("Enter the first number: "))
except ValueError:
    print("Invalid number. Please enter a valid number.")
    raise SystemExit

operation = input("Enter the operation (+, -, *, or /): ").strip()

try:
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid number. Please enter a valid number.")
    raise SystemExit

if operation == "+":
    result = first_number + second_number
elif operation == "-":
    result = first_number - second_number
elif operation == "*":
    result = first_number * second_number
elif operation == "/":
    if second_number == 0:
        print("Cannot divide by zero.")
        raise SystemExit
    result = first_number / second_number
else:
    print("Invalid operation. Please use +, -, *, or /. ")
    raise SystemExit

print(f"Result: {result}")
