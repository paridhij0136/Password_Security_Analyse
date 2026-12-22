
import re
from zxcvbn import zxcvbn


def analyze_password(password):

    # Step 1: Analyze password using zxcvbn
    result = zxcvbn(password)

    # Step 2: Get password strength score
    score = result["score"]

    # Step 3: Convert score into a readable label
    strength_levels = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"
    }

    strength = strength_levels[score]

    # Step 4: Check password characteristics
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Contains uppercase letters": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase letters": bool(re.search(r"[a-z]", password)),
        "Contains numbers": bool(re.search(r"[0-9]", password)),
        "Contains special characters": bool(re.search(r"[^A-Za-z0-9]", password))
    }

    # Step 5: Generate security recommendations
    suggestions = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")

    if not checks["Contains uppercase letters"]:
        suggestions.append("Include uppercase letters.")

    if not checks["Contains lowercase letters"]:
        suggestions.append("Include lowercase letters.")

    if not checks["Contains numbers"]:
        suggestions.append("Include numbers.")

    if not checks["Contains special characters"]:
        suggestions.append("Consider including special characters.")

    # Add recommendations from zxcvbn
    feedback = result["feedback"]

    if feedback["warning"]:
        suggestions.append(feedback["warning"])

    for suggestion in feedback["suggestions"]:
        if suggestion not in suggestions:
            suggestions.append(suggestion)

    # Step 6: Return the analysis report
    return {
        "score": score,
        "strength": strength,
        "checks": checks,
        "suggestions": suggestions
    }


# Test the function
if __name__ == "__main__":

    sample_password = "Summer123"

    report = analyze_password(sample_password)

    print("Password Security Report")
    print("-----------------------")
    print("Strength:", report["strength"])
    print("Score:", report["score"], "/ 4")

    print("\nPassword Characteristics:")

    for check, status in report["checks"].items():
        print(check, ":", "Passed" if status else "Failed")

    print("\nRecommendations:")

    for suggestion in report["suggestions"]:
        print("-", suggestion)
