# [ ] Q4. Add an element

# Take a fruit name from the user and append it to an existing fruit list.
# Input: ['apple', 'banana'], mango → Output: ['apple', 'banana', 'mango']

fruits = ["apple" , "banana"]
new_fruit = input("Enter fruit name")
fruits.append(new_fruit)
print(fruits)