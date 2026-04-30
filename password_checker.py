# ============================================
# PASSWORD STRENGTH CHECKER
# A beginner cybersecurity project
# ============================================

import re      # "re" helps us search for patterns in text
import math    # "math" helps us do calculations

# ---- A list of the most common passwords hackers try first ----
COMMON_PASSWORDS = [
    "password", "123456", "qwerty", "letmein", "admin",
    "welcome", "monkey", "dragon", "abc123", "iloveyou",
    "password1", "123456789", "football", "sunshine", "master"
]

# ============================================
# FUNCTION 1: Check what's inside the password
# ============================================
def check_criteria(password):
    """
    A "function" is like a mini-machine.
    You put something in (the password),
    it does work, and gives you a result.
    """

    # These are True/False checks — like yes/no questions
    has_upper  = bool(re.search(r'[A-Z]', password))   # Any capital letter?
    has_lower  = bool(re.search(r'[a-z]', password))   # Any small letter?
    has_digit  = bool(re.search(r'[0-9]', password))   # Any number?
    has_symbol = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))  # Any symbol?
    
    # len() counts how many characters are in the password
    length = len(password)
    
    # Return all results as a "dictionary" (like a labeled box)
    return {
        "length":     length,
        "has_upper":  has_upper,
        "has_lower":  has_lower,
        "has_digit":  has_digit,
        "has_symbol": has_symbol,
        "long_enough": length >= 8,    # Is it 8+ characters?
        "very_long":   length >= 12,   # Is it 12+ characters?
    }

# ============================================
# FUNCTION 2: Calculate how hard it is to crack
# ============================================
def calculate_entropy(password, criteria):
    """
    Entropy = how random/unpredictable your password is.
    Higher entropy = harder to crack = safer!
    """

    # Figure out the "pool" — all possible characters the hacker must try
    pool = 0
    if criteria["has_lower"]:  pool += 26   # a-z = 26 options
    if criteria["has_upper"]:  pool += 26   # A-Z = 26 more options
    if criteria["has_digit"]:  pool += 10   # 0-9 = 10 more options
    if criteria["has_symbol"]: pool += 32   # Symbols = ~32 options

    if pool == 0:
        return 0  # If no pool, entropy is zero

    # Formula: entropy = length × log2(pool)
    # log2 means "how many times do I multiply 2 to get this number?"
    # More characters + bigger pool = higher entropy = harder to crack
    entropy = criteria["length"] * math.log2(pool)
    
    return round(entropy, 2)  # Round to 2 decimal places

# ============================================
# FUNCTION 3: Estimate crack time in plain English
# ============================================
def crack_time_label(entropy):
    """
    Convert entropy (bits) into a human-friendly time estimate.
    We assume the hacker guesses 10 billion passwords per second
    — that's what modern cracking computers can do!
    """

    guesses_per_second = 10_000_000_000   # 10 billion (a fast hacking computer)
    
    # 2^entropy = total number of possible combinations
    combinations = 2 ** entropy
    
    # Time = combinations ÷ how fast they guess
    seconds = combinations / guesses_per_second

    # Now convert seconds into human-friendly language
    if seconds < 1:
        return "less than 1 second — INSTANTLY CRACKED!"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours"
    elif seconds < 31_536_000:
        return f"{int(seconds // 86400)} days"
    elif seconds < 3_153_600_000:
        return f"{int(seconds // 31_536_000)} years"
    else:
        return "millions of years — very safe!"

# ============================================
# FUNCTION 4: Calculate the strength score
# ============================================
def get_strength(password, criteria, entropy):
    """
    Give the password a score from 0-6 and a label.
    """

    # First: is it a commonly-known password?
    if password.lower() in COMMON_PASSWORDS:
        return 0, "VERY WEAK (common password — change immediately!)"

    # Count how many good things the password has
    score = 0
    if criteria["long_enough"]: score += 1   # At least 8 chars
    if criteria["very_long"]:   score += 1   # At least 12 chars (bonus!)
    if criteria["has_upper"]:   score += 1   # Has capital letters
    if criteria["has_lower"]:   score += 1   # Has small letters
    if criteria["has_digit"]:   score += 1   # Has numbers
    if criteria["has_symbol"]:  score += 1   # Has symbols

    # Match the score to a label
    labels = {
        0: "VERY WEAK",
        1: "WEAK",
        2: "WEAK",
        3: "FAIR",
        4: "GOOD",
        5: "STRONG",
        6: "VERY STRONG",
    }

    return score, labels.get(score, "UNKNOWN")

# ============================================
# FUNCTION 5: Give personalized advice
# ============================================
def get_tips(password, criteria):
    """
    Tell the user exactly what to fix.
    """
    tips = []

    if password.lower() in COMMON_PASSWORDS:
        tips.append("This password is on hacker 'top lists'. Change it now!")
    if not criteria["long_enough"]:
        tips.append("Make it at least 8 characters long.")
    if not criteria["very_long"]:
        tips.append("Try to reach 12+ characters for much better protection.")
    if not criteria["has_upper"]:
        tips.append("Add at least one UPPERCASE letter.")
    if not criteria["has_lower"]:
        tips.append("Add at least one lowercase letter.")
    if not criteria["has_digit"]:
        tips.append("Add at least one number (0-9).")
    if not criteria["has_symbol"]:
        tips.append("Add a special character like ! @ # $ %.")
    
    if not tips:
        tips.append("Great password! Use a different one for each account.")

    return tips

# ============================================
# FUNCTION 6: Print a visual strength bar
# ============================================
def print_strength_bar(score):
    """
    Draw a simple bar in the terminal so it looks visual.
    """
    filled = "█" * score         # Filled blocks
    empty  = "░" * (6 - score)   # Empty blocks
    print(f"  Strength: [{filled}{empty}] {score}/6")

# ============================================
# MAIN PROGRAM — this is where everything runs
# ============================================
def main():
    print("=" * 50)
    print("   PASSWORD STRENGTH CHECKER")
    print("   A cybersecurity learning tool")
    print("=" * 50)
    
    # Keep running until the user types "quit"
    while True:
        print()
        password = input("Enter a password to check (or 'quit' to exit): ")
        
        # Let the user exit the program
        if password.lower() == "quit":
            print("Stay secure! Goodbye.")
            break
        
        # Don't allow empty passwords
        if len(password) == 0:
            print("Please enter a password.")
            continue

        # Run all our functions
        criteria = check_criteria(password)
        entropy  = calculate_entropy(password, criteria)
        score, strength_label = get_strength(password, criteria, entropy)
        tips     = get_tips(password, criteria)
        crack    = crack_time_label(entropy)

        # ---- DISPLAY THE RESULTS ----
        print()
        print("-" * 50)
        print(f"  Password length  : {criteria['length']} characters")
        print(f"  Entropy          : {entropy} bits")
        print(f"  Estimated crack  : {crack}")
        print()
        print_strength_bar(score)
        print(f"  Overall strength : {strength_label}")
        print()
        
        # Show which checks passed or failed
        print("  Criteria check:")
        checks = [
            ("8+ characters",       criteria["long_enough"]),
            ("12+ characters",      criteria["very_long"]),
            ("Uppercase letters",   criteria["has_upper"]),
            ("Lowercase letters",   criteria["has_lower"]),
            ("Numbers",             criteria["has_digit"]),
            ("Special characters",  criteria["has_symbol"]),
        ]
        for label, passed in checks:
            icon = "✅" if passed else "❌"
            print(f"    {icon} {label}")
        
        print()
        print("  Tips to improve:")
        for tip in tips:
            print(f"    → {tip}")

        print("-" * 50)

# This line means: "Run main() when the file is run directly"
if __name__ == "__main__":
    main()