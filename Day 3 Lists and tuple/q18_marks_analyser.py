
# [ ] Q18. Student marks analyser

# Take marks of five subjects separately from the user and store them in a list. Calculate total, average, highest and lowest marks.
# Input: [80, 90, 75, 85, 70] → Total: 400, Average: 80, Highest: 90, Lowest: 70

marks = []
mark1 = int(input("Enter mark of 1st subject"))
marks.append(mark1)
mark2 = int(input("Enter mark of 2nd subject"))
marks.append(mark2)
mark3 = int(input("Enter mark of 3rd subject"))
marks.append(mark3)
mark4 = int(input("Enter mark of 4th subject"))
marks.append(mark4)
mark5 = int(input("Enter mark of 5th subject"))
marks.append(mark5)

total_marks = mark1+mark2+mark3+mark4+mark5
average = (total_marks)/5
highest = max(marks)
lowest = min(marks)
print(marks)
print(total_marks)
print(average)
print(highest)
print(lowest)