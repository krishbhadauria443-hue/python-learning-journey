# [ ] Q7. Voting eligibility

# Take a person's age and check whether they meet the minimum voting age of 18.
# Input: 19 → Output: Eligible by age

age = int(input("Enter your age"))
if (age>=18):
    print("You are Eligible to vote")
elif (age<18):
    print("You are not eligible to vote")