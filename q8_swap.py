#Q8. Swap two numbers
# Take two numbers as input and swap their values without using a third variable.
a = int(input( "enter first num"))
b = int(input("enter second num"))

a = a + b

b = a - b 
a = a - b 
print(a,b)
