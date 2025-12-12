# calculator.py

def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts two numbers."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers."""
    return x * y

def divide(x, y):
    """Divides two numbers, handling division by zero."""
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def calculator():
    """Main function to run the calculator program."""
    print("Welcome to the Simple Python Calculator!")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    print("-" * 25)

    while True:
        # Take input from the user
        choice = input("Enter choice (1/2/3/4/5): ")

        # Check if choice is one of the options
        if choice in ('1', '2', '3', '4'):
            try:
                # Get the numbers from the user
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid Input. Please enter numbers only.")
                continue # Skip the rest of the loop and start over

            result = None # Initialize result variable

            if choice == '1':
                result = add(num1, num2)
                print(f"{num1} + {num2} = {result}")

            elif choice == '2':
                result = subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")

            elif choice == '3':
                result = multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")

            elif choice == '4':
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            
            print("-" * 25) # Separator for next operation

        elif choice == '5':
            print("Thank you for using the calculator. Goodbye!")
            break # Exit the while loop

        else:
            print("Invalid Input. Please select a valid operation (1-5).")
            print("-" * 25)

if __name__ == "__main__":
    calculator()