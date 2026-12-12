#Q14. Reverse a number

# Take a three-digit positive integer and reverse it using arithmetic operators. Example: 123 → 321.

Integer = int(input ("Enter three digit postive integer"))
first = Integer//100
second = (Integer//10)%10
third = Integer%10

reverse = (third*100) + (second*10) + (first*1)

print(reverse)