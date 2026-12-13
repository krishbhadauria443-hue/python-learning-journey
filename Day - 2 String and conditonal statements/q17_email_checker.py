
# [ ] Q20. Email format checker

# Check whether an email contains exactly one @, has text before and after @, contains a dot after @ and has no spaces. This is a basic format check, not full email validation.
# Input: student@example.com → Output: Valid format

email = input("Enter your email")

counting = email.count("@")
position = email.find("@")
domain = email[position + 1:]
space = " " in email

if (counting == 1 and
        position > 0 and
        position < len(email) - 1 and
        "." in domain and
        space == False):
    print("Valid format")
else:
    print("Email formt is invalid")