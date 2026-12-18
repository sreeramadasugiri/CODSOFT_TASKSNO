
# CodSoft Task 2 - Calculator Application

# Function to get a valid number from the user
def get_number(prompt):

    while True:
        try:
            number = float(input(prompt))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Function to perform calculations
def calculate(num1, num2, operation):

    if operation == "+":
        return num1 + num2

    elif operation == "-":
        return num1 - num2

    elif operation == "*":
        return num1 * num2

    elif operation == "/":

        if num2 == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")

        return num1 / num2

    elif operation == "%":

        if num2 == 0:
            raise ZeroDivisionError("Modulo by zero is not allowed.")

        return num1 % num2

    elif operation == "**":
        return num1 ** num2

    else:
        raise ValueError("Invalid operation selected.")


# Main function
def main():

    print("\n========== PYTHON CALCULATOR ==========")

    while True:

        print("\nAvailable Operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulo (%)")
        print("6. Exponentiation (**)")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "7":
            print("Thank you for using Python Calculator!")
            break

        operations = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/",
            "5": "%",
            "6": "**"
        }

        if choice not in operations:
            print("Invalid choice! Please select between 1 and 7.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        operation = operations[choice]

        try:
            result = calculate(num1, num2, operation)

            print("\n========== CALCULATION RESULT ==========")
            print("First Number :", num1)
            print("Second Number:", num2)
            print("Operation    :", operation)
            print("Result       :", result)

        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Calculation Error:", error)

        again = input(
            "\nDo you want to perform another calculation? (y/n): "
        ).strip().lower()

        if again not in ("y", "yes"):
            print("Thank you for using Python Calculator!")
            break


# Program execution starts here
if __name__ == "__main__":
    main()
