# details = {
#     "key" : "value" ,
#     "subject" : ["python" , "oops", "numpy" , "pandas"],
#     "name" : "Tanmay",
# #     "course" : "BCA" , 
# #     "CGPA" : 9.6,
# # }
# # print(details)
# # print(type(details))
# # print(details["subject"])
# # details["name"] = "Tanmay Bhadauria"
# # details["surname"] = "Tanmay"
# # print(details)

# student = {
#     "name" : "tanmay" ,
#     "score" : {
#         "python" : 98,
#         "java" : 89,


#     }
# }
# # print(student)
# # print(student["score"])
# # print(student["score"]["python"])
# print(student.keys())
# print(student.values())
# print(student.items())
# print(student.get("score"))
# student.update({"city" : "jaipur"})
# print(student)


# #WAP to enter marks of 3 subjects from the user and store them in a dictionary .start with an empty dictionary & add one by one . USe subject name as key and marks as value
# total_marks = {}

# chem = int(input("Enter marks of chemistry"))
# phy = int(input("Enter marks of physics"))
# math = int(input("Enter marks of maths"))

# total_marks["Chemistry"] = chem
# total_marks["Physics"] = phy
# total_marks["Maths"] = math
# print(total_marks)

#figure out a way to store 9 and 9.0 as seperate values in the set 

num_decimal = str(9.0)
num = 9
sets = {num_decimal,num}
print(sets)
print(type(sets))