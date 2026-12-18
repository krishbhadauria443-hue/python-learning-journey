# Q11. Product price finder
# products = {    "milk": 60,    "bread": 40,    "rice": 80,    "apple": 120}
# Take a product name and quantity from the user. If the product exists, calculate its total price. Otherwise, print "Product not available".
products = {    
    "milk": 60,   
    "bread": 40,   
    "rice": 80,    
    "apple": 120
}

product_name = input("Enter product name you want to buy ")


if product_name in products:
    quantity= int(input("Enter your quantity"))
    print(products[product_name]*quantity)
else:
    print("product not found")



