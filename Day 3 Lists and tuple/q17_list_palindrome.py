
# [ ] Q17. List palindrome checker

# Check whether a list reads the same forwards and backwards.
# Input: [1, 2, 3, 2, 1] → Output: Palindrome
list1 = [1,2,3,2,1]
reversed_list = list1[::-1]
if list1 == reversed_list:
    print("This list is a palindrome")
else :
    print("This is not a palindrome")   
    