import re
import random
import string

# Simulated database/list of previously used passwords
password_history = ["Password@123", "Admin#2024"]

def generate_strong_password(length=12):
    """Generates a secure random password."""
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(length))

def analyze_password(password):
    print(f"\n--- Password Analysis for: '{password}' ---")
    
    # 1. Prevent Password Reuse Check
    if password in password_history:
        print("❌ Warning: You have used this password before! Please choose a new one.")
        print(f"💡 Suggested Strong Alternative: {generate_strong_password()}")
        return

    score = 0
    feedback = []

    # 2. Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Should be at least 8 characters long.")

    # 3. Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Must contain at least one uppercase letter (A-Z).")

    # 4. Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Must contain at least one lowercase letter (a-z).")

    # 5. Digit Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Must contain at least one number (0-9).")

    # 6. Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Must contain at least one special character (@, #, $, etc.).")

    # Output evaluation based on score
    if score == 5:
        print("✅ Password Strength: Very Strong!")
        password_history.append(password)  # Save the new valid password to history
    elif score >= 3:
        print("⚠️ Password Strength: Moderate.")
        print("Suggestions for improvement:")
        for item in feedback:
            print(f"  - {item}")
        print(f"💡 Suggested Strong Alternative: {generate_strong_password()}")
    else:
        print("❌ Password Strength: Weak.")
        print("Issues found:")
        for item in feedback:
            print(f"  - {item}")
        print(f"💡 Suggested Strong Alternative: {generate_strong_password()}")

# User Input
user_input = input("Enter a password to evaluate: ")
analyze_password(user_input)