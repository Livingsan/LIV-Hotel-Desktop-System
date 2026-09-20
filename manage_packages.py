import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont

from db_operations import DatabaseOperations
from app_config import APP_NAME


class ManagePackagesWindow(tk.Toplevel):
    """Package administration screen."""

    def __init__(self, parent):
        super().__init__(parent)
        self.title(f"{APP_NAME} | Package Management")
        self.geometry("1000x650")
        self.configure(bg="#f0f0f0")
        self.protocol("WM_DELETE_WINDOW", self.go_back)

        main = tk.Frame(self, bg="#f0f0f0")
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        tk.Label(main, text=f"{APP_NAME} | Package Management", font=tkFont.Font(family="Helvetica", size=16, weight="bold"),
                 bg="#f0f0f0", fg="#1a5490").pack(pady=10)

        details = tk.LabelFrame(main, text="Package Details", bg="#f0f0f0", font=("Helvetica", 10, "bold"))
        details.pack(fill=tk.X, pady=10)
        left, right = tk.Frame(details, bg="#f0f0f0"), tk.Frame(details, bg="#f0f0f0")
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.pkg_id_entry = self.field(left, "Package ID")
        self.pkg_id_entry.configure(state="readonly")
        self.name_entry = self.field(left, "Package Name")
        self.cost_entry = self.field(left, "Cost per Person (Rs.)")
        self.desc_entry = self.field(right, "Description")
        self.comp_entry = self.field(right, "Complementary")

        actions = tk.Frame(main, bg="#f0f0f0")
        actions.pack(fill=tk.X, pady=10)
        for text, color, command in (("Add Package", "#4CAF50", self.add_package),
                                     ("Update", "#1976D2", self.edit_package),
                                     ("Delete", "#F44336", self.delete_package),
                                     ("Clear", "#FF9800", self.clear_form),
                                     ("Back", "#9E9E9E", self.go_back),
                                     ("Main Page", "#1a5490", self.go_to_main_page)):
            tk.Button(actions, text=text, bg=color, fg="white", font=("Helvetica", 10, "bold"),
                      width=13, command=command).pack(side=tk.LEFT, padx=4)

        grid = tk.LabelFrame(main, text="Packages List", bg="#f0f0f0", font=("Helvetica", 10, "bold"))
        grid.pack(fill=tk.BOTH, expand=True, pady=10)
        columns = ("ID", "Name", "Cost (Rs.)", "Description", "Complementary")
        self.tree = ttk.Treeview(grid, columns=columns, show="headings", height=12)
        for name, width in zip(columns, (60, 150, 150, 250, 150)):
            self.tree.heading(name, text="Cost per Person (Rs.)" if name == "Cost (Rs.)" else name)
            self.tree.column(name, width=width)
        y_scroll = ttk.Scrollbar(grid, orient=tk.VERTICAL, command=self.tree.yview)
        x_scroll = ttk.Scrollbar(grid, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")
        grid.grid_rowconfigure(0, weight=1)
        grid.grid_columnconfigure(0, weight=1)
        self.tree.bind("<Double-1>", self.load_selected_package)
        self.load_packages()

    @staticmethod
    def field(parent, label):
        tk.Label(parent, text=f"{label}:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(5, 0))
        entry = ttk.Entry(parent, width=30)
        entry.pack(anchor="w", pady=(0, 10))
        return entry

    def form_values(self):
        values = tuple(entry.get().strip() for entry in (self.name_entry, self.cost_entry, self.desc_entry, self.comp_entry))
        if not all(values):
            messagebox.showerror("Missing details", "Fill in every package field.", parent=self)
            return None
        try:
            cost = int(values[1])
            if cost <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid cost", "Cost must be a positive whole number.", parent=self)
            return None
        return values[0], cost, values[2], values[3]

    def add_package(self):
        values = self.form_values()
        if values:
            self.finish_operation(DatabaseOperations.create_package(*values))

    def edit_package(self):
        values = self.form_values()
        package_id = self.pkg_id_entry.get().strip()
        if not package_id:
            messagebox.showerror("Select a package", "Select a package from the list before updating it.", parent=self)
        elif values:
            self.finish_operation(DatabaseOperations.update_package(package_id, *values))

    def delete_package(self):
        package_id = self.pkg_id_entry.get().strip()
        if not package_id:
            messagebox.showerror("Missing package ID", "Select a package from the list.", parent=self)
        elif messagebox.askyesno("Delete package", f"Delete package {package_id}?", parent=self):
            self.finish_operation(DatabaseOperations.delete_package(package_id))

    def finish_operation(self, result):
        success, message = result
        (messagebox.showinfo if success else messagebox.showerror)("Success" if success else "Error", message, parent=self)
        if success:
            self.clear_form()
            self.load_packages()

    def clear_form(self):
        self.pkg_id_entry.configure(state="normal")
        self.pkg_id_entry.delete(0, tk.END)
        self.pkg_id_entry.configure(state="readonly")
        for entry in (self.name_entry, self.cost_entry, self.desc_entry, self.comp_entry):
            entry.delete(0, tk.END)

    def load_packages(self):
        self.tree.delete(*self.tree.get_children())
        for package in DatabaseOperations.get_all_packages():
            self.tree.insert("", tk.END, values=package)

    def load_selected_package(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.pkg_id_entry.configure(state="normal")
        for entry, value in zip((self.pkg_id_entry, self.name_entry, self.cost_entry, self.desc_entry, self.comp_entry), values):
            entry.delete(0, tk.END)
            entry.insert(0, value)
        self.pkg_id_entry.configure(state="readonly")

    def go_back(self):
        self.destroy()

    def go_to_main_page(self):
        if messagebox.askyesno("Main Page", "Return to the login page?", parent=self):
            parent = self.master
            self.destroy()
            if parent and parent.winfo_exists():
                parent.destroy()
            import main
            main.LoginWindow().mainloop()
