
print("=================================")
print("	HK5 CALCULATOR")
print("	Version 5.0")
print("=================================")
print("Developer: HK5")


# FUNCTION 1: DISPLAY MENU
def show_menu():
    print("----------MAIN MENU----------")
    print("1. is addition(+)")
    print("2. is subtraction(-)")
    print("3. is multiplication(×)")
    print("4. is division(÷)")
    print("-----------------------------")

    choice = input("Choose an operation: ")
    return choice


# FUNCTION 2: GET NUMBERS
def get_numbers():
	while True:
		try:
			first = float(input("Enter first number: "))
			second = float(input("Enter second number: "))
			return first, second
		except ValueError:
			print("INVALID NUMBER. TRY AGAIN")

# FUNCTION 3: PERFORM CALCULATION
def calculate(a, b, choice):

    if choice == "1":
        return a + b

    elif choice == "2":
        return a - b

    elif choice == "3":
        return a * b

    elif choice == "4":
        if b == 0:
            print("ERROR: CANNOT DIVIDE BY ZERO")
            return None
        else:
            return a / b

    else:
        print("INVALID OPERATION")
        return None

running = True
# MAIN PROGRAM
while running:

    operation = show_menu()

    if operation not in ("1", "2", "3", "4"):
        print("INVALID OPERATION CHOSEN")
        continue

    a, b = get_numbers()

    result = calculate(a, b, operation)

    if result is not None:
        print("RESULT:", result)

    # REPEAT QUESTION
    while True:
        again = input("Calculate again? (yes/no): ").lower()

        if again == "yes":
            break

        elif again == "no":
            print("CALCULATOR CLOSED")
            running = False
            break

        else:
            print("INVALID ANSWER")