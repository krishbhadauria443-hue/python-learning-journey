# [ ] Q15. Leap year checker

# Check whether a year is a leap year. A year must be divisible by 400, or divisible by 4 but not by 100.
# Input: 2024 → Output: Leap year
year  = int(input("Enter your year "))

if (year%400==0):
    print("its a leap year")
elif (year%4==0 and year%100 != 0):
    print("its a leap year")
else:
    print("its not a leap year")
