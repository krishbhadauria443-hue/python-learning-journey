# Q7. Subject marks analyser

# Take marks of three subjects from the user and store them in a dictionary. Calculate the total, average, highest and lowest marks.

marks = {}

chem = int(input("Enter marks of chemistry"))
phy = int(input("Enter marks of physics"))
math = int(input("Enter marks of maths"))

marks["Chemistry"] = chem
marks["Physics"] = phy
marks["Maths"] = math
values = marks.values()
total_marks = sum(values)
average = total_marks/len(marks)
highest = max(values)
lowest = min(values)

print(total_marks)
print(average)
print(highest)
print(lowest)