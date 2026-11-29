
import re

password = input("Enter your password: ")

# Initialize score
score = 0

# Check password length
if len(password) >= 8:
    score += 1

# Check uppercase letters
if re.search(r"[A-Z]", password):
    score += 1

# Check lowercase letters
if re.search(r"[a-z]", password):
    score += 1

# Check digits
if re.search(r"[0-9]", password):
    score += 1

# Check special characters
if re.search(r"[@#$%&*!?]", password):
    score += 1

# Display password strength
if score <= 2:
    print("Password Strength: WEAK")
elif score <= 4:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")

# Suggestions
if len(password) < 8:
    print("Use at least 8 characters.")
if not re.search(r"[A-Z]", password):
    print("Add an uppercase letter.")
if not re.search(r"[a-z]", password):
    print("Add a lowercase letter.")
if not re.search(r"[0-9]", password):
    print("Add a number.")
if not re.search(r"[@#$%&*!?]", password):
    print("Add a special character.")
