
# [ ] Q16. Simple calculator

# Take two numbers and an operator (+, -, *, /). Perform the requested operation using conditional statements. Handle division by zero.
# Input: 20, 5, / [6n Output: 4

num1 = int(input("Enter your num1: "))
num2 = int(input("Enter your num2: "))

operator = input("Enter your operator: ")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)
else:
    print("Invalid operator")
    