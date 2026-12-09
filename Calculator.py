# Simple Calculator
# My first project

print("----- Calculator -----")

while True:
    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Wrong choice, try again")
        continue

    # taking input from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Answer =", num1 + num2)
    elif choice == "2":
        print("Answer =", num1 - num2)
    elif choice == "3":
        print("Answer =", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            print("Answer =", num1 / num2)