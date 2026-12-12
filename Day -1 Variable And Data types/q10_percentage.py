
#Q10. Percentage calculator
# Take marks of five subjects, each out of 100. Calculate total marks and percentage.

sub_1 = float(input("Enter Marks of Sub 1:"))
sub_2 = float(input("Enter Marks of Sub 2:"))
sub_3 = float(input("Enter Marks of Sub 3:"))
sub_4 = float(input("Enter Marks of Sub 4:"))
sub_5 = float(input("Enter Marks of Sub 5:"))

Total_marks = sub_1 + sub_2 + sub_3 + sub_4 + sub_5
Percentage = (Total_marks/500)*100

print("Your Total Marks Are :",Total_marks , "Percentage is " , Percentage)

