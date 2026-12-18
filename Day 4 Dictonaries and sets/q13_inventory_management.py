# Q13. Inventory management system
# inventory = {    "milk": 10,    "bread": 5,    "rice": 20}

# Take a product name, quantity and action (add or remove) from the user.

# Handle adding stock, removing stock, unavailable products, insufficient stock, invalid quantities and invalid actions.


inventory = {
    "milk": 10,
    "bread": 5,
    "rice": 20
}

product_name = input("Enter product name: ")
quantity = int(input("Enter your quantity: "))
action = input("Enter your action: ")

if product_name in inventory :
    if quantity > 0 :
        if action == "add" :
            old_stock = inventory[product_name]
            new_stock = old_stock + quantity
            inventory[product_name] = new_stock

        elif action == "remove" :
            if inventory[product_name] >= quantity:
                old_stock = inventory[product_name]
                new_stock = old_stock - quantity
                inventory[product_name] = new_stock
            else:
                print("Insufficient Quantity")
        else:
            print("Invalid action")
    else:
        print("Invalid Stock")

else:
    print("Producr not found")
print(inventory)