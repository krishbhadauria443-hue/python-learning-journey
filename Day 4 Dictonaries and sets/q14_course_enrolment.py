# Q14. Student course enrolment system
# python_students = {"Rahul", "Aman", "Rohit"}java_students = {"Aman", "Rohit", "Karan"}

# Find students enrolled in both courses, only Python, only Java, 
# at least one course and exactly one course. Also display the total number of unique students


python_students = {"Rahul", "Aman", "Rohit"}
java_students = {"Aman", "Rohit", "Karan"}

both_courses = python_students.intersection(java_students)
only_python = python_students.difference(java_students)
only_java = java_students.difference(python_students)
exact_one_course = python_students.symmetric_difference(java_students)
least_one_course =  python_students.union(java_students)
unique_students = len(least_one_course)
print(both_courses)
print(only_java)
print(only_python)
print(exact_one_course)
print(unique_students)
print(least_one_course)
