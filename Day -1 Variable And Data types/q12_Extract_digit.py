#Q12. Extract digits

# Take a three-digit positive integer and print each digit separately. Example: 527 → 5, 2, 7.
Integer = int(input("Enter your three digit positive integer"))
first = Integer//100
second = (Integer//10)%10
third = Integer%10
print (first , second , third)
