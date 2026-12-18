# Q15. Contact book system
# contacts = {    "Rahul": "1234567890",    "Aman": "2345678901",    "Rohit": "3456789012"}


# Take a contact name and action from the user.
# Action	Operation
# Add	Add a new contact
# Search	Display contact number
# Update	Update an existing contact
# Remove	Delete an existing contact

# Handle duplicate contacts, unavailable contacts and invalid actions.

contacts = {    
    "Rahul": "1234567890",    
    "Aman": "2345678901",    
    "Rohit": "3456789012"}

contact_name = input("Enter contact name ")
action = input ("Enter the action")

if action == "add":
    if contact_name not in contacts :
        phone_number = input("Enter your phone number")
        contacts[contact_name] = phone_number
    else:
        print("Contact already exists")
elif action == "search" :
    if contact_name in contacts :
        print(contacts[contact_name])
    else:
        print("Contact not found")
elif action == "update" :
    if contact_name in contacts :
        phone_number = input("Enter your phone number")
        contacts[contact_name] = phone_number
    else:
        print("Unavailable Contact")
elif action == "remove" :
    if contact_name in contacts :
        contacts.pop(contact_name)
    else:
        print("Contact not found")

else:
    print("Invalid Action")
print(contacts)