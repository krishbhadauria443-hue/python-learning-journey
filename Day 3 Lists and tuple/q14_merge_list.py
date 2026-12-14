# [ ] Q14. Merge two lists

# Combine two lists into one list and sort the resulting list.
# Input: [10, 30, 50], [20, 40, 60] → Output: [10, 20, 30, 40, 50, 60]

list1 =  [10, 30, 50]
list2 = [20, 40, 60]

merge = list1+list2
merge.sort()
print(merge)
