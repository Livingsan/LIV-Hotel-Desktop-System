import csv
import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox, filedialog
import tkinter.font as tkFont

from db_operations import DatabaseOperations
from app_config import APP_NAME


def spreadsheet_safe_value(value):
    """Keep formula-like untrusted text literal when opened in spreadsheet software."""
    if not isinstance(value, str):
        return value
    first_content = next(
        (
            character for character in value
            if not character.isspace() and ord(character) >= 0x20
            and ord(character) != 0x7f and character != "\ufeff"
        ),
        "",
    )
    if first_content in ("=", "+", "-", "@"):
        return "'" + value
    return value


class ManageReservationsWindow(tk.Toplevel):
    """Reservation screen; customers are limited to their own records."""

    def __init__(self, parent, username, is_admin=False):
        super().__init__(parent)
        self.username, self.is_admin = username, is_admin
        self.title(f"{APP_NAME} | Reservation Management")
        self.geometry("1100x720")
        self.configure(bg="#f0f0f0")
        self.protocol("WM_DELETE_WINDOW", self.go_back)

        main = tk.Frame(self, bg="#f0f0f0")
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        title = f"{APP_NAME} | {'Manage All Reservations' if is_admin else 'My Reservations'}"
        tk.Label(main, text=title, font=tkFont.Font(family="Helvetica", size=16, weight="bold"),
                 bg="#f0f0f0", fg="#1a5490").pack(pady=10)

        form = tk.LabelFrame(main, text="Reservation Details", bg="#f0f0f0", font=("Helvetica", 10, "bold"))
        form.pack(fill=tk.X, pady=8)
        left, right = tk.Frame(form, bg="#f0f0f0"), tk.Frame(form, bg="#f0f0f0")
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=12, pady=8)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=12, pady=8)
        self.res_id_entry = self.field(left, "Reservation ID (auto-generated)", readonly=True)
        self.name_entry = self.field(left, "Full Name")
        self.email_entry = self.field(left, "Email Address")
        self.mobile_entry = self.field(left, "Mobile")
        self.date_entry = self.field(right, "Reservation Date (YYYY-MM-DD)")
        tk.Label(right, text="Package:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(4, 1))
        self.package_var = tk.StringVar()
        self.package_combo = ttk.Combobox(right, textvariable=self.package_var, width=30, state="readonly")
        self.package_combo.pack(anchor="w", pady=(0, 7))
        self.package_combo.bind("<<ComboboxSelected>>", self.calculate_cost)
        self.cost_per_person_entry = self.field(right, "Cost Per Person (auto)", readonly=True)
        self.pax_entry = self.field(right, "Number of People")
        self.pax_entry.bind("<KeyRelease>", self.calculate_cost)
        self.cost_entry = self.field(right, "Total Amount (auto)", readonly=True)

        if is_admin:
            tk.Label(right, text="Reservation Status:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(4, 1))
            self.status_var = tk.StringVar(value="Pending")
            self.status_combo = ttk.Combobox(right, textvariable=self.status_var, width=30, state="readonly",
                                             values=("Pending", "Confirmed", "Cancelled", "Completed"))
            self.status_combo.pack(anchor="w", pady=(0, 7))

        actions = tk.Frame(main, bg="#f0f0f0")
        actions.pack(fill=tk.X, pady=8)
        buttons = [("Add Reservation", "#4CAF50", self.create_reservation),
                   ("Update", "#1976D2", self.edit_reservation),
                   ("Delete", "#F44336", self.delete_reservation),
                   ("Cancel", "#D32F2F", self.cancel_reservation),
                   ("Clear", "#FF9800", self.reset_form),
                   ("Download", "#9C27B0", self.download_reservation),
                   ("Back", "#9E9E9E", self.go_back)]
        if is_admin:
            buttons.insert(3, ("Update Status", "#00695C", self.update_status))
        for text, color, command in buttons:
            tk.Button(actions, text=text, bg=color, fg="white", font=("Helvetica", 10, "bold"),
                      width=13, command=command).pack(side=tk.LEFT, padx=3)

        grid = tk.LabelFrame(main, text="All Reservations" if is_admin else "My Reservations",
                             bg="#f0f0f0", font=("Helvetica", 10, "bold"))
        grid.pack(fill=tk.BOTH, expand=True, pady=8)
        self.columns = ("ID", "Customer", "Full Name", "Package", "Package Cost", "People", "Total", "Date", "Status")
        self.tree = ttk.Treeview(grid, columns=self.columns, show="headings", height=12)
        for column, width in zip(self.columns, (80, 100, 130, 150, 100, 70, 100, 100, 100)):
            self.tree.heading(column, text=column)
            self.tree.column(column, width=width)
        y_scroll = ttk.Scrollbar(grid, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=y_scroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        grid.grid_rowconfigure(0, weight=1)
        grid.grid_columnconfigure(0, weight=1)
        self.tree.bind("<Double-1>", self.load_selected_reservation)
        self.load_package_choices()
        self.load_reservations()

    @staticmethod
    def field(parent, label, readonly=False):
        tk.Label(parent, text=f"{label}:", bg="#f0f0f0", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(4, 1))
        entry = ttk.Entry(parent, width=33, state="readonly" if readonly else "normal")
        entry.pack(anchor="w", pady=(0, 7))
        return entry

    def load_package_choices(self):
        self.package_map = {f"{package[0]} - {package[1]}": package for package in DatabaseOperations.get_all_packages()}
        self.package_combo["values"] = tuple(self.package_map)

    def selected_package(self):
        return self.package_map.get(self.package_var.get())

    def calculate_cost(self, event=None):
        package = self.selected_package()
        try:
            people = int(self.pax_entry.get().strip())
            if people <= 0:
                raise ValueError
        except ValueError:
            people = 0
        price = int(package[2]) if package else 0
        self.set_readonly(self.cost_per_person_entry, price if package else "")
        self.set_readonly(self.cost_entry, price * people if package and people else "")

    @staticmethod
    def set_readonly(entry, value):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        if value != "":
            entry.insert(0, str(value))
        entry.configure(state="readonly")

    def form_values(self):
        package = self.selected_package()
        values = [self.name_entry.get().strip(), self.email_entry.get().strip(), self.mobile_entry.get().strip(), self.date_entry.get().strip()]
        if not all(values) or not package:
            messagebox.showerror("Missing details", "Fill in all details and select a package.", parent=self)
            return None
        try:
            people = int(self.pax_entry.get().strip())
            if people <= 0:
                raise ValueError
            datetime.strptime(values[3], "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid details", "Use a valid date and a positive number of people.", parent=self)
            return None
        return (*values, package[0], people)

    def create_reservation(self):
        values = self.form_values()
        if values:
            self.finish(DatabaseOperations.create_reservation(self.username, *values))

    def edit_reservation(self):
        reservation_id = self.res_id_entry.get().strip()
        values = self.form_values()
        if not reservation_id:
            messagebox.showerror("Select a reservation", "Select a reservation from the list before updating.", parent=self)
        elif values:
            self.finish(DatabaseOperations.update_reservation(reservation_id, None if self.is_admin else self.username, *values))

    def delete_reservation(self):
        reservation_id = self.res_id_entry.get().strip()
        if reservation_id and messagebox.askyesno("Delete reservation", f"Delete reservation {reservation_id}?", parent=self):
            self.finish(DatabaseOperations.delete_reservation(reservation_id, None if self.is_admin else self.username))

    def cancel_reservation(self):
        reservation_id = self.res_id_entry.get().strip()
        if reservation_id and messagebox.askyesno("Cancel reservation", f"Cancel reservation {reservation_id}?", parent=self):
            self.finish(DatabaseOperations.cancel_reservation(reservation_id, None if self.is_admin else self.username))

    def update_status(self):
        reservation_id = self.res_id_entry.get().strip()
        if reservation_id:
            self.finish(DatabaseOperations.update_reservation_status(reservation_id, self.status_var.get()))

    def finish(self, result):
        success, message = result
        (messagebox.showinfo if success else messagebox.showerror)("Success" if success else "Error", message, parent=self)
        if success:
            self.reset_form()
            self.load_reservations()

    def reset_form(self):
        for entry in (self.res_id_entry, self.name_entry, self.email_entry, self.mobile_entry, self.date_entry,
                      self.cost_per_person_entry, self.pax_entry, self.cost_entry):
            self.set_readonly(entry, "") if str(entry.cget("state")) == "readonly" else entry.delete(0, tk.END)
        self.package_var.set("")
        if self.is_admin:
            self.status_var.set("Pending")

    def load_reservations(self):
        self.tree.delete(*self.tree.get_children())
        reservations = DatabaseOperations.get_all_reservations() if self.is_admin else DatabaseOperations.get_customer_reservations(self.username)
        for reservation in reservations:
            self.tree.insert("", tk.END, values=(reservation[0], reservation[1], reservation[2], reservation[7],
                                                   reservation[8], reservation[9], reservation[10], reservation[5], reservation[11]))

    def load_selected_reservation(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return
        reservation_id = self.tree.item(selected[0], "values")[0]
        reservation = DatabaseOperations.get_reservation(reservation_id, None if self.is_admin else self.username)
        if not reservation:
            return
        self.set_readonly(self.res_id_entry, reservation[0])
        for entry, value in zip((self.name_entry, self.email_entry, self.mobile_entry, self.date_entry), reservation[2:6]):
            entry.delete(0, tk.END); entry.insert(0, value or "")
        display = f"{reservation[6]} - {reservation[7]}"
        self.package_var.set(display)
        self.set_readonly(self.cost_per_person_entry, reservation[8])
        self.pax_entry.delete(0, tk.END); self.pax_entry.insert(0, reservation[9])
        self.set_readonly(self.cost_entry, reservation[10])
        if self.is_admin:
            self.status_var.set(reservation[11] or "Pending")

    def download_reservation(self):
        reservation_id = self.res_id_entry.get().strip()
        reservation = DatabaseOperations.get_reservation(reservation_id, None if self.is_admin else self.username) if reservation_id else None
        if not reservation:
            messagebox.showerror("Select a reservation", "Select one of your reservations first.", parent=self)
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")], initialfile=f"reservation_{reservation_id}.csv")
        if path:
            with open(path, "w", newline="") as output:
                writer = csv.writer(output)
                writer.writerow(("Reservation ID", "Customer", "Full Name", "Email", "Mobile", "Date", "Package ID", "Package", "Cost Per Person", "People", "Total", "Status"))
                writer.writerow(spreadsheet_safe_value(value) for value in reservation[:12])
            messagebox.showinfo("Download complete", "Reservation saved successfully.", parent=self)

    def go_back(self):
        self.destroy()

    def go_to_main_page(self):
        self.destroy()
