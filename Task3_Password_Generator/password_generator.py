
# CodSoft Task 3 - Password Generator

import secrets
import string


# Function to generate a secure password
def generate_password(length, use_lower, use_upper,
                      use_digits, use_symbols):

    character_groups = []

    if use_lower:
        character_groups.append(string.ascii_lowercase)

    if use_upper:
        character_groups.append(string.ascii_uppercase)

    if use_digits:
        character_groups.append(string.digits)

    if use_symbols:
        character_groups.append("!@#$%^&*()-_=+[]{};:,.?")

    if not character_groups:
        raise ValueError("Select at least one character type.")

    if length < len(character_groups):
        raise ValueError(
            "Password length must be at least "
            + str(len(character_groups))
        )

    # Generate at least one character from each selected group
    password_characters = []

    for group in character_groups:
        password_characters.append(secrets.choice(group))

    # Combine all selected character groups
    all_characters = "".join(character_groups)

    # Generate remaining password characters
    remaining_length = length - len(password_characters)

    for i in range(remaining_length):
        password_characters.append(
            secrets.choice(all_characters)
        )

    # Securely shuffle the generated characters
    for i in range(len(password_characters) - 1, 0, -1):

        random_index = secrets.randbelow(i + 1)

        password_characters[i], password_characters[random_index] = (
            password_characters[random_index],
            password_characters[i]
        )

    return "".join(password_characters)


# Function to get user preferences
def get_yes_no(prompt):

    while True:

        answer = input(prompt + " (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True

        elif answer in ("n", "no"):
            return False

        else:
            print("Invalid input! Please enter y or n.")


# Main function
def main():

    print("\n========== PASSWORD GENERATOR ==========")

    while True:

        try:
            length = int(input("\nEnter password length: "))

            if length <= 0:
                print("Password length must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    print("\nSelect Password Complexity:")

    use_lower = get_yes_no("Include lowercase letters?")
    use_upper = get_yes_no("Include uppercase letters?")
    use_digits = get_yes_no("Include numbers?")
    use_symbols = get_yes_no("Include special characters?")

    try:

        password = generate_password(
            length,
            use_lower,
            use_upper,
            use_digits,
            use_symbols
        )

        print("\n========== GENERATED PASSWORD ==========")
        print("Password Length:", length)
        print("Generated Password:", password)

        print("\nPlease store your password securely.")

    except ValueError as error:
        print("\nError:", error)

    again = input(
        "\nDo you want to generate another password? (y/n): "
    ).strip().lower()

    if again in ("y", "yes"):
        main()
    else:
        print("Thank you for using Password Generator!")


# Program execution starts here
if __name__ == "__main__":
    main()
