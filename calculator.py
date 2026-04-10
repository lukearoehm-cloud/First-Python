first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))
print("Select the operation you want to perform:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
operation = int(input("Enter the number corresponding to the operation: "))
if operation == 1:
    result = first_number + second_number
    print(f"The result of addition is: {result}")
elif operation == 2:
    result = first_number - second_number
    print(f"The result of subtraction is: {result}")
elif operation == 3:
    result = first_number * second_number
    print(f"The result of multiplication is: {result}")
elif operation == 4:
    if second_number != 0:
        result = first_number / second_number
        print(f"The result of division is: {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation selected. Please try again.")
