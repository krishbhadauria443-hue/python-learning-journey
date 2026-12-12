#Q11. Gross salary calculator

# Take basic salary as input. HRA is 20% and DA is 10% of basic salary. Calculate gross salary.
Basic_Salary  = int(input("Enter Your Basic Salary :"))
Hra = Basic_Salary*(20/100)
Da = Basic_Salary*(10/100)
Total_Salary = Basic_Salary + Hra + Da
print("Your Total Salary is : ", Total_Salary)