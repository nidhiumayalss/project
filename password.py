
import re
import secrets
import string

def check_password(password):

    score = 0

    # Check password length
    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    # Check common passwords
    common_passwords = [
        "password",
        "12345678",
        "qwerty123",
        "admin123",
        "password123"
    ]

    if password.lower() in common_passwords:
        return "Weak", score

    # Evaluate strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score


def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    password = ''.join(
        secrets.choice(characters) for _ in range(16)
    )

    return password


# Main program
password = input("Enter your password: ")

strength, score = check_password(password)

print("\nPassword Strength:", strength)
print("Score:", score, "/ 6")

if strength != "Strong":
    print("Suggested Strong Password:",
          generate_password())
else:
    print("Your password is strong!")
