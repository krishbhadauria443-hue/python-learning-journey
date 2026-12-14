# [ ] Q16. Second-largest distinct number

# Find the second-largest distinct number in a list without using max(). Assume all numbers are different.
# Input: [45, 12, 89, 33, 67] → Output: 67
lis =  [45, 12, 89, 33, 67]
lis.sort()
second_largest = lis[-2]
print(lis)
print(second_largest)