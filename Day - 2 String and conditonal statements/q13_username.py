# [ ] Q14. Username validator

# Check whether a username contains at least 5 characters and does not contain spaces.
# Input: python123 → Output: Valid username

str = input("Enter your string")
length = len(str)
space = str.find(" ")
if (length >=5 and space == -1):
    print("Its a valid username")
else:
    print("it is not a valid username")