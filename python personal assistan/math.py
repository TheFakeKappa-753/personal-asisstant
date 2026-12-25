FirstNumb = float (input("enter your first number: "))
secondNumb = float (input("enter your second number: "))
operation = input("enter the operation you want to perform (+, -, *, /): ")

if operation == "+":
    result = FirstNumb + secondNumb
    print(f"The result of {FirstNumb} + {secondNumb} is: {result}")

elif operation == "-":
    result = FirstNumb - secondNumb
    print(f"The result of {FirstNumb} - {secondNumb} is: {result}")

elif operation == "*":
    result = FirstNumb * secondNumb
    print(f"The result of {FirstNumb} * {secondNumb} is: {result}")

elif operation == "/":
    if secondNumb != 0:
        result = FirstNumb / secondNumb
        print(f"The result of {FirstNumb} / {secondNumb} is: {result}")
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid operation!")