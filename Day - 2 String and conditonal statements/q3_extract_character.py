#Q3. Extract characters

# Take a string of at least five characters and print its first three and last three characters.
# Input: Programming → Output: Pro, ing

str = input("Enter word of at least 5 characters")

first_three = str[0:3]
last_three = str[-3:]
print(first_three,last_three)
