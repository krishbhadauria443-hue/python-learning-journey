# [ ] Q11. Largest of three numbers

# Take three numbers and print the largest using conditional statements, without max().
# Input: 25, 78, 42 → Output: 78

num1 = int(input("Enter your first number"))
num2 = int(input("Enter your second number"))
num3 = int(input("Enter your third number"))

if (num1 >= num2 and num1 >= num3) :
    print("The greatest number is ", num1)
elif (num2 > num1 and num2 > num3):
    print("The greatest number is ",num2)
else:
    print("The greatest number is ", num3)