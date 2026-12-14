
# [ ] Q10. Count occurrences in a tuple

# Take a number from the user and count its occurrences in a predefined tuple.
# Tuple: (10, 20, 10, 30, 10), Input: 10 → Output: 3

tup = (10,20,10,40,34,24,20,10,60,20,20,50,20,60)
find_occurences = int(input("Enter your element to find its occurences"))
total_count = tup.count(find_occurences)
print(total_count)
