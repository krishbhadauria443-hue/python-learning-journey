# [ ] Q20. Duplicate number checker

# Take a number from the user and check how many times it occurs in a predefined list. Print whether it is absent, appears once or is duplicated.
# List: [10, 20, 30, 20, 40, 20], Input: 20 → Output: Duplicate, occurs 3 times


lis = [10, 20, 30, 20, 40, 20]
number = int(input("Enter your number"))

duplicate = lis.count(number)

if duplicate > 1 :
    print("its a dulicate number occur " ,duplicate , "times")
elif duplicate == 1  :
    print("Number is present")
else:
    print("Numbr is absent")

