"""Mini-Project 3: Password Strength Checker using regex and rule scoring."""

import re


def check_password_strength(password: str) -> dict[str, object]:
    """Evaluate password strength and return score, label, and feedback."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Contains uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase letter": bool(re.search(r"[a-z]", password)),
        "Contains digit": bool(re.search(r"\d", password)),
        "Contains special character": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(checks.values())
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    suggestions = [rule for rule, passed in checks.items() if not passed]
    return {"score": score, "max_score": len(checks), "strength": strength, "missing": suggestions}


if __name__ == "__main__":
    print("=== Password Strength Checker ===")
    test_passwords = ["abc123", "Python2026", "Ai&Ds@2026!"]
    for pwd in test_passwords:
        result = check_password_strength(pwd)
        masked = pwd[0] + "*" * (len(pwd) - 2) + pwd[-1] if len(pwd) > 2 else "*" * len(pwd)
        print(f"  {masked:14} -> {result['score']}/{result['max_score']} ({result['strength']})")
        if result["missing"]:
            print(f"     Missing: {', '.join(result['missing'])}")
