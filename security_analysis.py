
import re


def analyze_security(password):

    risks = []

    # Check for repeated characters
    if re.search(r"(.)\1{2,}", password):
        risks.append("Contains repeated characters.")

    # Check for sequential numbers
    if re.search(r"012|123|234|345|456|567|678|789", password):
        risks.append("Contains sequential numbers.")

    # Check for common password patterns
    common_patterns = [
        "password",
        "admin",
        "qwerty",
        "welcome",
        "iloveyou"
    ]

    for pattern in common_patterns:
        if pattern in password.lower():
            risks.append("Contains a commonly used password pattern.")
            break

    # Check for keyboard patterns
    if "qwerty" in password.lower():
        risks.append("Contains a predictable keyboard pattern.")

    # Generate security status
    if len(risks) == 0:
        status = "No obvious patterns detected"
    else:
        status = "Potential security risks detected"

    return {
        "status": status,
        "risks": risks
    }


if __name__ == "__main__":

    test_password = "Password123"

    report = analyze_security(test_password)

    print("Advanced Security Analysis")
    print("--------------------------")

    print("Status:", report["status"])

    if report["risks"]:
        for risk in report["risks"]:
            print("-", risk)
    else:
        print("No obvious security risks found.")
