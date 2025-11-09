# calculator_with_file_handling.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b


def save_to_file(expression, result):
    """Save each calculation to a file named 'history.txt'."""
    with open("history.txt", "a") as file:   # 'a' = append mode
        file.write(f"{expression} = {result}\n")


def show_history():
    """Display the calculation history."""
    try:
        with open("history.txt", "r") as file:
            content = file.read()
            if content == "":
                print("No history found.")
            else:
                print("\n--- Calculation History ---")
                print(content)
    except FileNotFoundError:
        print("No history file found yet.")


def calculator():
    while True:
        print("\nSimple Calculator with File Handling")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Show History")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    result = add(num1, num2)
                    expression = f"{num1} + {num2}"
                elif choice == '2':
                    result = subtract(num1, num2)
                    expression = f"{num1} - {num2}"
                elif choice == '3':
                    result = multiply(num1, num2)
                    expression = f"{num1} * {num2}"
                elif choice == '4':
                    result = divide(num1, num2)
                    expression = f"{num1} / {num2}"

                print(f"Result: {result}")
                save_to_file(expression, result)

            except ValueError:
                print("Invalid input! Please enter numeric values.")

        elif choice == '5':
            show_history()

        elif choice == '6':
            print("Exiting calculator... Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Run the calculator
calculator()
