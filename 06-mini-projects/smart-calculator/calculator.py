user_choice = 'Y'

def add(number1,number2):
    return number1 + number2
def subtract(number1,number2):
    return number1 - number2
def multiply(number1,number2):
    return number1 * number2
def divide(number1,number2):
    if number2 != 0:
        return number1 / number2
    else:
        return "Division by zero is not allowed."
def floor_divide(number1,number2):
    if number2 != 0:
        return number1 // number2
    else:
        return "Floor Division by zero is not allowed."
def modulus(number1,number2):
    if number2 != 0:
        return number1 % number2
    else:
        return "Modulus by zero is not allowed."

while user_choice == 'Y':
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    print("--------------------------------")
    print("CHOICES")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Floor Division")
    print("6. Modulus")
    print("--------------------------------")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print("Addition of two numbers is:", add(num1, num2))
    elif choice == 2:
        print("Subtraction of two numbers is:", subtract(num1, num2))
    elif choice == 3:
        print("Multiplication of two numbers is:", multiply(num1, num2))
    elif choice == 4:
        print("Division of two numbers is:", divide(num1, num2))
    elif choice == 5:
        print("Floor Division of two numbers is:", floor_divide(num1, num2))
    elif choice == 6:
        print("Modulus of two numbers is:", modulus(num1, num2))
    else:
        print("Invalid choice. Please select a valid option.")
        
    user_choice = input("Do you want to continue? (Y/N): ").strip().upper()
