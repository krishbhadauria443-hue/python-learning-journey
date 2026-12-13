
# [ ] Q10. Palindrome checker

# Check whether a string reads the same forwards and backwards.
# Input: madam → Output: Palindrome

str = input("Enter your string")

forward = str[:]
backward = str[::-1]

if(forward == backward):
    print("The given string is a palindrome")
else:
    print("it is not a palindrome")