# [ ] Q9. Reverse a list

# Reverse a list using both slicing and the reverse() method. Start with the original list for each approach.
# Input: [1, 2, 3, 4, 5] → Output: [5, 4, 3, 2, 1]

lis =  [1, 2, 3, 4, 5]
lis.reverse()
print(lis)

lis = [1,2,3,4,5]
reversed_list = lis[::-1]
print(reversed_list)