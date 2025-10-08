import re

def check_password_strength(password):
    strength_points = 0
    remarks = ""

    # Length check
    if len(password) < 6:
        remarks = "Password too short! Use at least 8 characters."
        return "Weak", remarks
    elif len(password) >= 8:
        strength_points += 1

    # Uppercase and lowercase check
    if re.search(r"[a-z]", password) and re.search(r"[A-Z]", password):
        strength_points += 1
    else:
        remarks += " Include both uppercase and lowercase letters."

    # Numbers check
    if re.search(r"\d", password):
        strength_points += 1
    else:
        remarks += " Add at least one number."

    # Special characters check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength_points += 1
    else:
        remarks += " Add at least one special character."

    # Common weak passwords
    weak_passwords = ["password", "123456", "qwerty", "abc123", "admin"]
    if password.lower() in weak_passwords:
        return "Very Weak", "This is a common password. Please choose a stronger one."

    # Final evaluation
    if strength_points <= 2:
        return "Weak", remarks
    elif strength_points == 3:
        return "Moderate", "Good, but you can make it stronger!"
    else:
        return "Strong", "Excellent password! Keep it safe."

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter your password: ")
    strength, feedback = check_password_strength(password)
    print(f"\nPassword Strength: {strength}")
    print(f"Feedback: {feedback}")

if __name__ == "__main__":
    main()
