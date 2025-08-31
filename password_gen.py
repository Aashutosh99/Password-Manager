import random
import pyperclip
import string


class PasswordGenerator:
    """Generates random secure passwords."""

    def generate(self) -> str:
        """Generate and return a random password. Also copies it to clipboard."""
        letters = list(string.ascii_letters)  # 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
        numbers = list(string.digits)  # '0123456789'
        symbols = list("!#$%&()*+")

        password_letters = [random.choice(letters) for _ in range(random.randint(8, 10))]
        password_symbols = [random.choice(symbols) for _ in range(random.randint(2, 4))]
        password_numbers = [random.choice(numbers) for _ in range(random.randint(2, 4))]

        password_list = password_letters + password_symbols + password_numbers
        random.shuffle(password_list)

        password = "".join(password_list)
        pyperclip.copy(password)
        return password
