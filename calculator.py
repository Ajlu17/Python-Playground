# Basic Python Calculator 

operator = input("""
╔══════════════════════════════════════╗
║       PYTHON CALCULATOR              ║
╚══════════════════════════════════════╝

Choose an operator:
  [+] Add
  [-] Subtract
  [*] Multiply
  [/] Divide

Enter operator: """).strip()

num1 = float(input("Please input number 1: "))
num2 = float(input("Please input number 2: "))

if operator == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operator == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operator == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operator == "/":
    if num2 == 0:
        print("Cannot divide by 0.")

    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")

else:
    print(f"{operator} is not a valid operator.")