# sets = {1,2,34,4,3,2, "hello" , "world"}
# print(sets)
# print(type(sets))
# print(len(sets)) # TOTAL NUMBERS OF ELEMENTS IN THE SET

# empty = set()
# print(empty)
# print(type(empty))


collection1  = {1,2,5,6,8653,34567,"svdbf" , "afsdgh" , "afgth"}
collection2 = {1,2,4,5,8653,34567,"ecvv", "wrevbtgwfv"}

# collection1.add(5423)
# print(collection1)
# collection1.remove(34567)
# print(collection1)
# collection1.pop()
# print(collection1)
# collection1.clear()
# print(collection1)

unions = collection1.union(collection2)
print(unions)

intersections = collection1.intersection(collection2)
print(intersections)


