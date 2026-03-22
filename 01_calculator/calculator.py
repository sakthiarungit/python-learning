# ============================================================
# Project 1: Command-Line Calculator
# Concepts covered:
#   - Variables & data types (int, float, str)
#   - User input with input()
#   - Functions with def
#   - Conditionals (if/elif/else)
#   - Loops (while)
#   - Error handling (try/except)
# ============================================================


# --- FUNCTIONS ---
# A function is a reusable block of code. We define it once and call it many times.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # We check for division by zero before performing the operation
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def get_number(prompt):
    """
    Ask the user for a number. Keep asking until they enter a valid one.
    This uses a 'while' loop and 'try/except' for error handling.
    """
    while True:  # Loop forever until we explicitly 'break' out
        try:
            # input() always returns a string, so we convert it to float
            value = float(input(prompt))
            return value
        except ValueError:
            # This runs if float() fails (e.g., user typed "abc")
            print("  Invalid input. Please enter a number.\n")


def get_operation():
    """Ask the user to pick an operation."""
    print("\nOperations:")
    print("  1. Add      (+)")
    print("  2. Subtract (-)")
    print("  3. Multiply (*)")
    print("  4. Divide   (/)")

    while True:
        choice = input("\nChoose an operation (1/2/3/4): ").strip()
        if choice in ("1", "2", "3", "4"):
            return choice
        print("  Invalid choice. Please enter 1, 2, 3, or 4.")


def calculate(choice, a, b):
    """Run the chosen operation and return the result."""
    if choice == "1":
        result = add(a, b)
        symbol = "+"
    elif choice == "2":
        result = subtract(a, b)
        symbol = "-"
    elif choice == "3":
        result = multiply(a, b)
        symbol = "*"
    else:
        result = divide(a, b)
        symbol = "/"

    return result, symbol


# --- MAIN PROGRAM ---
# This block only runs when you execute this file directly (not when imported)

def main():
    print("=" * 40)
    print("      Simple Python Calculator")
    print("=" * 40)

    # The main loop keeps the calculator running until the user quits
    while True:
        # Get inputs from the user
        a = get_number("Enter first number:  ")
        b = get_number("Enter second number: ")

        # Get the operation
        choice = get_operation()

        # Calculate and display the result
        result, symbol = calculate(choice, a, b)

        print(f"\n  {a} {symbol} {b} = {result}")  # f-string for formatting

        # Ask if they want to continue
        again = input("\nCalculate again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nGoodbye!")
            break  # Exit the while loop


# Standard Python entry point
if __name__ == "__main__":
    main()
