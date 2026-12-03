
# Menu Driven Calculator Using Functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    if b == 0:
        return "Error! Modulus by zero is not allowed."
    return a % b


while True:
    print("\n===== MENU DRIVEN CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    if choice == 7:
        print("Thank you for using the calculator!")
        break

    if choice >= 1 and choice <= 6:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            print("Result =", add(num1, num2))

        elif choice == 2:
            print("Result =", subtract(num1, num2))

        elif choice == 3:
            print("Result =", multiply(num1, num2))

        elif choice == 4:
            print("Result =", divide(num1, num2))

        elif choice == 5:
            print("Result =", power(num1, num2))

        elif choice == 6:
            print("Result =", modulus(num1, num2))

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")

    repeat = input("\nDo you want to perform another calculation? (yes/no): ")

    if repeat.lower() != "yes":
        print("Thank you for using the calculator!")
        break
