import re

def check_password_strength(password):

    score = 0

    # length check
    if len(password) >= 8:
        score += 1

    # lowercase
    if re.search("[a-z]", password):
        score += 1

    # uppercase
    if re.search("[A-Z]", password):
        score += 1

    # numbers
    if re.search("[0-9]", password):
        score += 1

    # special characters
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1


    if score <= 2:
        return "Weak password"

    elif score == 3 or score == 4:
        return "Medium password"

    else:
        return "Strong password"


password = input("Enter a password: ")

result = check_password_strength(password)

print("Password strength:", result)