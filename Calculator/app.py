while True:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))


    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice == "1":
        result = first_number + second_number
        print("Answer =", result)

    elif choice == "2":
        result = first_number - second_number
        print("Answer =", result)

    elif choice == "3":
        result = first_number * second_number
        print("Answer =", result)

    elif choice == "4":
        if second_number != 0:
            result = first_number / second_number
            print("Answer =", result)
        else:
            print("Error! Division by zero is not allowed.")

    elif choice == "5":
        print("Thank you!")
        break
    
    else:
        print("Invalid Choice!")