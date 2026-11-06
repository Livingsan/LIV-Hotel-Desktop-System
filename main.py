import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import tkinter.font as tkFont

from db_init import initialize_database
from db_operations import DatabaseOperations
from admin_menu import AdminMenuWindow
from customer_menu import CustomerMenuWindow
from app_config import APP_NAME, ADMIN_USERNAME, ADMIN_PASSWORD


class LoginWindow(tk.Tk):
    """Login window for the LIV Hotel management system."""

    def __init__(self):
        super().__init__()
        initialize_database()
        self.title(f"{APP_NAME} | Secure Sign In")
        self.geometry("500x480")
        self.resizable(False, False)
        self.configure(bg="#f0f0f0")
        self.center_window()

        main_frame = tk.Frame(self, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        tk.Label(main_frame, text=APP_NAME, font=tkFont.Font(family="Helvetica", size=24, weight="bold"),
                 bg="#f0f0f0", fg="#1a5490").pack(pady=(0, 5))
        tk.Label(main_frame, text="Hotel Management System", font=("Helvetica", 14),
                 bg="#f0f0f0", fg="#555").pack(pady=(0, 20))

        type_frame = tk.Frame(main_frame, bg="#f0f0f0")
        type_frame.pack(pady=10)
        tk.Label(type_frame, text="Account Type:", bg="#f0f0f0", font=("Helvetica", 10)).pack(side=tk.LEFT, padx=5)
        self.account_type = tk.StringVar(value="customer")
        ttk.Radiobutton(type_frame, text="Admin", variable=self.account_type, value="admin").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(type_frame, text="Customer", variable=self.account_type, value="customer").pack(side=tk.LEFT, padx=5)

        # One shared form column keeps labels and input fields aligned.
        form_frame = tk.Frame(main_frame, bg="#f0f0f0")
        form_frame.pack(fill=tk.X, padx=55, pady=(15, 0))
        tk.Label(form_frame, text="Username:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.username_entry = ttk.Entry(form_frame, width=40)
        self.username_entry.pack(fill=tk.X, pady=(0, 15))
        tk.Label(form_frame, text="Password:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.password_entry = ttk.Entry(form_frame, width=40, show="*")
        self.password_entry.pack(fill=tk.X)
        self.username_entry.focus()

        self.bind("<Return>", lambda event: self.login())
        button_frame = tk.Frame(main_frame, bg="#f0f0f0")
        button_frame.pack(pady=25)
        for text, color, width, command in (
            ("Login", "#1a5490", 12, self.login),
            ("Register", "#4CAF50", 12, self.open_register),
            ("Reset Password", "#FF9800", 14, self.reset_password),
            ("Exit", "#f44336", 10, self.exit_app),
        ):
            tk.Button(button_frame, text=text, bg=color, fg="white", font=("Helvetica", 10, "bold"),
                      width=width, command=command).pack(side=tk.LEFT, padx=4)

    def center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.winfo_width()) // 2
        y = (self.winfo_screenheight() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if not username or not password:
            messagebox.showerror("Missing details", "Enter both a username and password.")
            return
        valid = (DatabaseOperations.admin_login(username, password)
                 if self.account_type.get() == "admin"
                 else DatabaseOperations.customer_login(username, password))
        if not valid:
            message = "The selected account type or credentials are incorrect."
            if self.account_type.get() == "admin" and not (ADMIN_USERNAME and ADMIN_PASSWORD):
                message = "Administrator credentials are not configured. Copy .env.example to .env and set LIV_HOTEL_ADMIN_USERNAME and LIV_HOTEL_ADMIN_PASSWORD."
            messagebox.showerror("Login failed", message)
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
            return
        self.destroy()
        dashboard = AdminMenuWindow(username) if self.account_type.get() == "admin" else CustomerMenuWindow(username)
        dashboard.mainloop()

    def open_register(self):
        RegisterWindow(self)

    def reset_password(self):
        admin_username = simpledialog.askstring(
            "Administrator verification", "Enter the administrator username:", parent=self
        )
        if admin_username is None:
            return
        admin_password = simpledialog.askstring(
            "Administrator verification", "Enter the administrator password:", show="*", parent=self
        )
        if admin_password is None:
            return
        username = simpledialog.askstring("Reset Password", "Enter the customer username:", parent=self)
        if username is None:
            return
        email = simpledialog.askstring(
            "Reset Password", "Enter the email address registered to this account:", parent=self
        )
        if email is None:
            return
        new_password = simpledialog.askstring("Reset Password", "Enter a new password:", show="*", parent=self)
        if new_password is None:
            return
        if (
            not admin_username.strip() or not admin_password or not username.strip() or not email.strip()
            or len(new_password) < DatabaseOperations.MIN_CUSTOMER_PASSWORD_LENGTH
        ):
            messagebox.showerror(
                "Invalid details", "Provide administrator credentials, matching customer account details, and a password of at least 8 characters."
            )
            return
        success, message = DatabaseOperations.reset_password(
            admin_username.strip(), admin_password, username.strip(), email.strip(), new_password
        )
        (messagebox.showinfo if success else messagebox.showerror)("Password reset" if success else "Reset failed", message)

    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.destroy()


class RegisterWindow(tk.Toplevel):
    """Customer registration window."""

    def __init__(self, parent):
        super().__init__(parent)
        self.title(f"{APP_NAME} | Create Account")
        self.geometry("520x420")
        self.resizable(False, False)
        self.configure(bg="#f0f0f0")
        self.transient(parent)
        self.grab_set()
        main_frame = tk.Frame(self, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=45, pady=20)
        tk.Label(main_frame, text=f"{APP_NAME} | Create New Account", font=("Helvetica", 16, "bold"),
                 bg="#f0f0f0", fg="#1a5490").pack(pady=(0, 20))
        self.username_entry = self.add_field(main_frame, "Username")
        self.email_entry = self.add_field(main_frame, "Email Address")
        self.password_entry = self.add_field(main_frame, "Password", show="*")
        self.confirm_password_entry = self.add_field(main_frame, "Confirm Password", show="*")
        self.username_entry.focus()
        button_frame = tk.Frame(main_frame, bg="#f0f0f0")
        button_frame.pack(pady=15)
        tk.Button(button_frame, text="Register", bg="#4CAF50", fg="white", width=12,
                  font=("Helvetica", 10, "bold"), command=self.register).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Back", bg="#9E9E9E", fg="white", width=12,
                  font=("Helvetica", 10, "bold"), command=self.destroy).pack(side=tk.LEFT, padx=5)
        self.bind("<Return>", lambda event: self.register())

    @staticmethod
    def add_field(parent, label, show=None):
        tk.Label(parent, text=f"{label}:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(3, 2))
        entry = ttk.Entry(parent, width=40, show=show)
        entry.pack(fill=tk.X, pady=(0, 8))
        return entry

    def register(self):
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        confirmation = self.confirm_password_entry.get().strip()
        if not all((username, email, password, confirmation)):
            messagebox.showerror("Missing details", "Fill in every field.", parent=self)
            return
        if (
            "@" not in email or password != confirmation
            or len(password) < DatabaseOperations.MIN_CUSTOMER_PASSWORD_LENGTH
        ):
            messagebox.showerror("Invalid details", "Use a valid email, matching passwords, and at least 8 password characters.", parent=self)
            return
        success, message = DatabaseOperations.register_customer(username, email, password)
        if success:
            messagebox.showinfo("Registration complete", message, parent=self)
            self.destroy()
        else:
            messagebox.showerror("Registration failed", message, parent=self)


if __name__ == "__main__":
    LoginWindow().mainloop()
