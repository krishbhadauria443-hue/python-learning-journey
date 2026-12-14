# [ ] Q13. List membership checker

# Create a list of five student names. Take a name from the user and check whether it exists in the list.
# Output: Student found or Student not found

student_list = ["tanmay" , "adarsh " , "ujjwal" , "nitin " , "prateek"]
check_name = input("enter your name to check :").lower.strip

if check_name in student_list :
    print("Student Found")
else:
    print("Student not found")  