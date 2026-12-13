# [ ] Q17. Login system

# Set a sample username and password in your program. Check both user inputs and display whether login is successful, username is incorrect or password is incorrect.
# Use fictional credentials only.

username = "tanmay"
password = 1234

user = input("Enter your USername ")
passwor = int(input("Enter your pass"))

if username == user and password == passwor :
    print("Login Successful!!!!")
elif username != user and password != passwor :
    print("Both are invalid")
elif password != passwor :
    print("Password is incorrect")
else :
    print("Username is incorrect")
