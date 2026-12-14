 # [ ] Q15. Tuple to list conversion

# Convert a tuple into a list, change its second element to 100, and convert it back into a tuple.
# Input: (10, 20, 30) → Output: (10, 100, 30)
tup = (10,20,30)
lis = list(tup)
print(lis)
lis[1]  = 100
print(lis)
tupl = tuple(lis)
print(tupl)