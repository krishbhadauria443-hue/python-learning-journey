#Q9. Discount calculator
# Take product price and discount percentage as input. Calculate the final price.

Price = int(input("Enter Product Price"))
Discount = int(input("Enter discount percentage"))

Final_Price = (Price) - Price*(Discount/100)

print("Your Final Price of the product is : ", Final_Price)
