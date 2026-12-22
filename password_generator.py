
import secrets
import string


def generate_password(length=16):

    # Define characters available for password generation
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+"

    # Combine all character groups
    all_characters = uppercase + lowercase + digits + symbols

    # Ensure at least one character from each group
    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    # Fill the remaining password length
    for i in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Randomize character positions
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


if __name__ == "__main__":

    new_password = generate_password(24)

    print("Generated Secure Password:")
    print(new_password)

