import json
from tkinter import messagebox


class StorageHandler:
    """Handles saving and retrieving login details from JSON file."""

    def __init__(self, filename="data.json"):
        self.filename = filename

    def save(self, website: str, email: str, password: str):
        """Save new login details into JSON file."""
        new_data = {website: {"email": email, "password": password}}

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        data.update(new_data)

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def search(self, website: str):
        """Retrieve login details for a website."""
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            messagebox.showerror(title="Error", message="No data file found")
            return None
        except json.JSONDecodeError:
            messagebox.showerror(title="Error", message="Data file is empty or corrupted")
            return None

        return data.get(website)
