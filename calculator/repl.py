from calculator.operations import add, subtract, multiply, divide

OPERATIONS = {
    "1": ("Addition", add),
    "2": ("Subtraction", subtract),
    "3": ("Multiplication", multiply),
    "4": ("Division", divide),
}

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def run():
    print("Welcome to the Command-Line Calculator!")
    while True:
        print("\nSelect an operation:")
        for key, (name, _) in OPERATIONS.items():
            print(f"  {key}. {name}")
        print("  q. Quit")

        choice = input("\nEnter choice: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break
        elif choice not in OPERATIONS:
            print("Invalid choice. Please select a valid option.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        name, operation = OPERATIONS[choice]
        try:
            result = operation(a, b)
            print(f"\n{name} result: {result}")
        except ValueError as e:
            print(f"Error: {e}")