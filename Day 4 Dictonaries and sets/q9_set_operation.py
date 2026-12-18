# Q9. Set operations
# Perform union, intersection, difference (A − B) and symmetric difference.
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
mix = A.union(B)
common = A.intersection(B)
diff = A.difference(B)
symm = A.symmetric_difference(B)

print(mix)
print(common)
print(diff)
print(symm)