# Given the following nested dictionary:
# students = {    "Rahul": {"Maths": 80, "Python": 90},    "Aman": {"Maths": 75, "Python": 85},    "Rohit": {"Maths": 60, "Python": 70}}


# Take a student name and subject name from the user.

# Handle all three possibilities:
# 1. Student and subject exist — display the marks.
# 2. Student does not exist — print "Student not found".
# 3. Student exists but subject does not exist — print "Subject not found".


students = {
    "Rahul": {"Maths": 80, "Python": 90},
    "Aman": {"Maths": 75, "Python": 85},
    "Rohit": {"Maths": 60, "Python": 70}
}

student_name = input("Enter student name")
sub_name = input("Enter your subject name ")

if student_name in students:
    if sub_name in students[student_name] :
        print(students[student_name][sub_name])
    else:
        print("Subject not found")
else:
    print("Student not found")