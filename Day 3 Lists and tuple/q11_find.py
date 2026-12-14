# [ ] Q11. Find the index

# Take a number from the user and print its first index in a tuple. If the number does not exist, print 'Not found'.
# Tuple: (12, 25, 35, 45), Input: 35 → Output: 2

tup = (12, 25, 35, 45)
num = int(input("Enter your number"))
if num in tup :
    print(tup.index(num))
else:
    print("Not Found")
