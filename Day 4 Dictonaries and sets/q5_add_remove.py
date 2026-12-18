# Take a fruit name from the user, add it to the set, remove "banana" and display the updated set.
fruits = {"apple", "banana", "mango"}
fruit = input("enter fruit name you like to eat :")
fruits.add(fruit)
fruits.remove("banana")
print(fruits)