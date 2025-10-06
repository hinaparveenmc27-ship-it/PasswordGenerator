import random
import string
import os
import time
try:
    import pyperclip
except ImportError:
    pyperclip = None

# -----------------------------
# Password Generator Functions
# -----------------------------
def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    """
    Generate a secure random password with the selected character options.
    """
    char_pool = ''
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation

    if not char_pool:
        raise ValueError("No character sets selected!")

    password = ''.join(random.choice(char_pool) for _ in range(length))
    return password


# -----------------------------
# Helper Functions
# -----------------------------
def save_to_file(password, filename="passwords.txt"):
    """
    Save generated password to a text file with timestamp.
    """
    with open(filename, "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {password}\n")
    print(f"✅ Password saved to {filename}\n")


def copy_to_clipboard(password):
    """
    Copy password to clipboard if pyperclip is installed.
    """
    if pyperclip:
        pyperclip.copy(password)
        print("📋 Password copied to clipboard!\n")
    else:
        print("⚠️ pyperclip not installed. Run 'pip install pyperclip' to enable clipboard feature.\n")


def print_banner():
    print("=" * 40)
    print("     🔐 ADVANCED PASSWORD GENERATOR")
    print("=" * 40)


def get_user_preferences():
    """
    Ask user for input options interactively.
    """
    try:
        length = int(input("Enter password length (default 12): ") or 12)
        use_upper = input("Include uppercase letters? (y/n): ").lower() != 'n'
        use_lower = input("Include lowercase letters? (y/n): ").lower() != 'n'
        use_digits = input("Include digits? (y/n): ").lower() != 'n'
        use_symbols = input("Include symbols? (y/n): ").lower() != 'n'
        return length, use_upper, use_lower, use_digits, use_symbols
    except ValueError:
        print("❌ Invalid input. Using default settings.")
        return 12, True, True, True, True


def main():
    print_banner()
    while True:
        length, use_upper, use_lower, use_digits, use_symbols = get_user_preferences()
        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

        print("\n🔑 Generated Password:")
        print(f"{password}\n")

        if input("Copy to clipboard? (y/n): ").lower() == 'y':
            copy_to_clipboard(password)

        if input("Save to file? (y/n): ").lower() == 'y':
            save_to_file(password)

        again = input("Generate another password? (y/n): ").lower()
        if again == 'n':
            print("👋 Goodbye! Stay secure.")
            break
        os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    main()
