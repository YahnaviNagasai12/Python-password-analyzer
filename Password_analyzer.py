import re

print("===================================")
print("   PASSWORD SECURITY ANALYZER")
print("===================================")

password = input("Enter your password: ")
print("Password received successfully!")

print("\nAnalyzing password...")

score = 0

if len(password) >= 8:
    score += 25

if re.search(r"[A-Z]", password):
    score += 15

if re.search(r"[a-z]", password):
    score += 15

if re.search(r"[0-9]", password):
    score += 15

if re.search(r"[^A-Za-z0-9]", password):
    score += 15

if len(password) >= 12:
    score += 15

print("Password score:", score, "/ 100")

if score < 40:
    rating = "Weak"
elif score < 60:
    rating = "Fair"
elif score < 80:
    rating = "Good"
else:
    rating = "Strong"

print("Password rating:", rating)

common_passwords = [
    "12345",
    "password",
    "password123",
    "123456",
    "qwerty"
]

if password.lower() in common_passwords:
    print("Warning: This is a common password!")
else:
    print("This password is not in our common-password list.")

print("\nSecurity Recommendations:")

if len(password) < 8:
    print("- Use at least 8 characters.")

if not re.search(r"[A-Z]", password):
    print("- Add an uppercase letter.")

if not re.search(r"[a-z]", password):
    print("- Add a lowercase letter.")

if not re.search(r"[0-9]", password):
    print("- Add a number.")

if not re.search(r"[^A-Za-z0-9]", password):
    print("- Add a special character, such as @ or !.")

if len(password) >= 12 and score >= 80:
    print("- Good job! Your password meets the basic checks.")

    
