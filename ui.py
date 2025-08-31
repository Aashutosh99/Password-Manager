from tkinter import *
from tkinter import messagebox
from password_gen import PasswordGenerator
from storage import StorageHandler


class PasswordManagerUI:
    """Tkinter UI for Password Manager."""

    def __init__(self):
        self.generator = PasswordGenerator()
        self.storage = StorageHandler()

        self.window = Tk()
        self.window.title("Password Manager")
        self.window.config(padx=50, pady=50)

        # ---------------------------- UI SETUP ------------------------------- #
        self.canvas = Canvas(height=160, width=160)
        self.logo_img = PhotoImage(file="assets/logo.png")
        self.canvas.create_image(80, 80, image=self.logo_img)
        self.canvas.grid(row=0, column=1)

        # Labels
        Label(text="Website:").grid(row=1, column=0)
        Label(text="Email/Username:").grid(row=2, column=0)
        Label(text="Password:").grid(row=3, column=0)

        # Entries
        self.website_entry = Entry(width=26)
        self.website_entry.grid(row=1, column=1)
        self.website_entry.focus()

        self.email_entry = Entry(width=36)
        self.email_entry.grid(row=2, column=1, columnspan=2)
        self.email_entry.insert(0, "aashutosh@gmail.com")

        self.password_entry = Entry(width=26)
        self.password_entry.grid(row=3, column=1)

        # Buttons
        Button(text="Generate", command=self.generate_password).grid(row=3, column=2)
        Button(text="Add", width=30, command=self.save_password).grid(row=4, column=1, columnspan=2)
        Button(text="Search", command=self.search_password).grid(row=1, column=2)

        self.window.mainloop()

    # ---------------------------- BUTTON METHODS ------------------------------- #
    def generate_password(self):
        """Generate a password and display in entry."""
        password = self.generator.generate()
        self.password_entry.delete(0, END)
        self.password_entry.insert(0, password)

    def save_password(self):
        """Save website, email, and password into storage."""
        website = self.website_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        if not website or not email or not password:
            messagebox.showerror(title="Error", message="Fields cannot be empty")
            return

        is_ok = messagebox.askokcancel(
            title=website,
            message=f"Website: {website}\nEmail: {email}\nPassword: {password}\n\nSave these details?"
        )

        if is_ok:
            self.storage.save(website, email, password)
            self.website_entry.delete(0, END)
            self.password_entry.delete(0, END)

    def search_password(self):
        """Search and display login details for a website."""
        website = self.website_entry.get()

        if not website:
            messagebox.showerror(title="Error", message="Please enter a website to search")
            return

        result = self.storage.search(website)
        if result:
            messagebox.showinfo(
                title="Login Details",
                message=f"Website: {website}\nEmail: {result['email']}\nPassword: {result['password']}"
            )
        else:
            messagebox.showinfo(title="Not Found", message=f"No details found for {website}")
