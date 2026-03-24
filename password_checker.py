import getpass
import string


def analyze_password(password: str) -> dict:
    checks = {
        "length": len(password) >= 8,
        "uppercase": any(char.isupper() for char in password),
        "lowercase": any(char.islower() for char in password),
        "numbers": any(char.isdigit() for char in password),
        "symbols": any(char in string.punctuation for char in password),
    }

    score = sum(checks.values())

    if len(password) >= 12:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = []
    if not checks["length"]:
        suggestions.append("Use at least 8 characters.")
    if len(password) < 12:
        suggestions.append("Make it 12 or more characters for better security.")
    if not checks["uppercase"]:
        suggestions.append("Add at least one uppercase letter.")
    if not checks["lowercase"]:
        suggestions.append("Add at least one lowercase letter.")
    if not checks["numbers"]:
        suggestions.append("Include at least one number.")
    if not checks["symbols"]:
        suggestions.append("Include at least one symbol, like ! or @.")

    return {
        "checks": checks,
        "score": score,
        "strength": strength,
        "suggestions": suggestions,
    }


def print_report(password: str) -> None:
    result = analyze_password(password)

    print("\nPassword Strength Report")
    print("-" * 26)
    print(f"Length (8+ chars): {'Yes' if result['checks']['length'] else 'No'}")
    print(f"Uppercase letters: {'Yes' if result['checks']['uppercase'] else 'No'}")
    print(f"Lowercase letters: {'Yes' if result['checks']['lowercase'] else 'No'}")
    print(f"Numbers: {'Yes' if result['checks']['numbers'] else 'No'}")
    print(f"Symbols: {'Yes' if result['checks']['symbols'] else 'No'}")
    print(f"\nScore: {result['score']}/6")
    print(f"Strength: {result['strength']}")

    if result["suggestions"]:
        print("\nSuggestions:")
        for suggestion in result["suggestions"]:
            print(f"- {suggestion}")
    else:
        print("\nSuggestions:")
        print("- Your password already meets the recommended checks.")


def main() -> None:
    print("Password Strength Checker")
    print("Analyze your password securely in the CLI.")
    password = getpass.getpass("Enter a password to analyze: ")

    if not password:
        print("No password entered. Exiting.")
        return

    print_report(password)


if __name__ == "__main__":
    main()
