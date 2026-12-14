product = ['milk', 'bread', 'rice']

product_name = input("Enter your product name: ")
action = input("Enter your action: ")

if action == "add":
    product.append(product_name)

elif action == "remove":
    if product_name in product:
        product.remove(product_name)
    else:
        print("Product not found")

else:
    print("Invalid action")

print(product)