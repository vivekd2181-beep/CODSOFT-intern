def calculator():
    """
    Performs basic arithmetic operations based on user input.
    """
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return

    operation = input("Enter the operation (addition, subtraction, multiplication, division): ").lower()

    result = None

    if operation == "addition":
        result = num1 + num2
    elif operation == "subtraction":
        result = num1 - num2
    elif operation == "multiplication":
        result = num1 * num2
    elif operation == "division":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero.")
            return
    else:
        print("Invalid operation. Please choose from addition, subtraction, multiplication, or division.")
        return

    print(f"The result of {num1} {operation} {num2} is: {result}")


calculator()