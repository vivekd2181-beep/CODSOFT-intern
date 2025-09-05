import random
import string

def generate_password(length, complexity):
    """
    Generates a random password based on specified length and complexity.

    Args:
        length (int): The desired length of the password.
        complexity (str): The complexity level ('low', 'medium', 'high').

    Returns:
        str: The generated password.
    """
    if complexity == 'low':
        characters = string.ascii_lowercase + string.digits
    elif complexity == 'medium':
        characters = string.ascii_letters + string.digits
    elif complexity == 'high':
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        raise ValueError("Invalid complexity level. Choose 'low', 'medium', or 'high'.")

    if length < 1:
        raise ValueError("Password length must be at least 1.")

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("Welcome to the Password Generator!")

    while True:
        try:
            password_length = int(input("Enter the desired password length: "))
            if password_length <= 0:
                print("Password length must be a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number for the length.")

    while True:
        password_complexity = input("Enter password complexity (low, medium, high): ").lower()
        if password_complexity in ['low', 'medium', 'high']:
            break
        else:
            print("Invalid complexity. Please choose 'low', 'medium', or 'high'.")

    try:
        new_password = generate_password(password_length, password_complexity)
        print(f"\nGenerated Password: {new_password}")
    except ValueError as e:
        print(f"Error: {e}")

    print("\nHere's an example of a strong password!")