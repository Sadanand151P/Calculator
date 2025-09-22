def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero(0) is undefined."
    return a / b

def display_menu():
    print("\n Calculator ")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

def get_numbers():
    try:
        num1 = float(input("Enter your first number: "))
        num2 = float(input("Enter your second number: "))
        return num1, num2
    except ValueError:
        print("Invalid input.\nPlease enter integer values.")
        return get_numbers()

def main():
    while True:
        display_menu()
        choice = input("Choose an operation (1-5): ")

        if choice == '5':
            print("Thanks for exit......")
            break

        if choice in ['1', '2', '3', '4']:
            num1, num2 = get_numbers()

            if choice == '1':
                result = add(num1, num2)
                op = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                op = '-'
            elif choice == '3':
                result = multiply(num1, num2)
                op = '*'
            elif choice == '4':
                result = divide(num1, num2)
                op = '/'

            print(f"\nYour result is: \n{num1} {op} {num2} = {result}")
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()