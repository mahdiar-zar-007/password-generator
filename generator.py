import string
import secrets


def generate_password(length, uppercase, lowercase, numbers, symbols):
    characters = ""
    password = ""

    # Build character pool
    if uppercase:
        characters += string.ascii_uppercase

    if lowercase:
        characters += string.ascii_lowercase

    if numbers:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    # Check if character pool is empty
    if not characters:
        return None

    # Generate password
    for i in range(length):
        password += secrets.choice(characters)

    return password
