# Q6. Student marks finder

# Create a dictionary containing five students and their marks. Take a student name from the user and display their marks. If the student does not exist, print "Student not found".
student_marks = {
    "tanmay" : 98,
    "krishna" : 80,
    "adarsh" : 78,
    "ujjawal" : 56,
    "nitin" : 55,
    }
name = input("Enter a student name")

if name in student_marks :
    print(student_marks[name])
else :
    print("Student not found")