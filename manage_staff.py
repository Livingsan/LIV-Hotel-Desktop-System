import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import tkinter.font as tkFont
import os
from db_operations import DatabaseOperations
from app_config import APP_NAME

class ManageStaffWindow(tk.Toplevel):
    """Manage Staff Window for Admin"""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title(f"{APP_NAME} | Staff Management")
        self.geometry("1150x760")
        
        self.configure(bg='#f0f0f0')
        self.photo_data = None
        
        # Main frame
        main_frame = tk.Frame(self, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=16, weight="bold")
        title_label = tk.Label(main_frame, text=f"{APP_NAME} | Staff Management", 
                              font=title_font, bg='#f0f0f0', fg='#1a5490')
        title_label.pack(pady=10)
        
        # Search frame
        search_frame = tk.Frame(main_frame, bg='#f0f0f0')
        search_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(search_frame, text="Search by Name:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind('<KeyRelease>', self.search_staff)
        
        search_btn = tk.Button(search_frame, text="Search", bg='#1976D2', fg='white',
                              font=("Helvetica", 10, "bold"), width=10, command=self.search_staff)
        search_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(search_frame, text="Clear", bg='#FF9800', fg='white',
                             font=("Helvetica", 10, "bold"), width=10, command=self.clear_search)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Input frame
        input_frame = tk.LabelFrame(main_frame, text="Staff Details", bg='#f0f0f0', font=("Helvetica", 10, "bold"))
        input_frame.pack(fill=tk.X, pady=10)
        
        # Create 3 columns
        col1_frame = tk.Frame(input_frame, bg='#f0f0f0')
        col1_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        col2_frame = tk.Frame(input_frame, bg='#f0f0f0')
        col2_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        col3_frame = tk.Frame(input_frame, bg='#f0f0f0')
        col3_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Column 1
        tk.Label(col1_frame, text="Staff ID:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.staff_id_entry = ttk.Entry(col1_frame, width=25)
        self.staff_id_entry.pack(anchor='w', pady=(0, 10))
        self.staff_id_entry.configure(state='readonly')
        
        tk.Label(col1_frame, text="Full Name:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.name_entry = ttk.Entry(col1_frame, width=25)
        self.name_entry.pack(anchor='w', pady=(0, 10))
        
        tk.Label(col1_frame, text="Gender:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.gender_var = tk.StringVar()
        gender_combo = ttk.Combobox(col1_frame, textvariable=self.gender_var, width=23, state='readonly')
        gender_combo['values'] = ('Male', 'Female', 'Other')
        gender_combo.pack(anchor='w', pady=(0, 10))
        
        tk.Label(col1_frame, text="Department:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.dept_var = tk.StringVar()
        dept_combo = ttk.Combobox(col1_frame, textvariable=self.dept_var, width=23, state='readonly')
        dept_combo['values'] = ('maintenance', 'kitchen', 'housekeeping', 'banquets')
        dept_combo.pack(anchor='w', pady=(0, 10))
        
        # Column 2
        tk.Label(col2_frame, text="Address:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.address_entry = ttk.Entry(col2_frame, width=25)
        self.address_entry.pack(anchor='w', pady=(0, 10))
        
        tk.Label(col2_frame, text="Contact Number:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.contact_entry = ttk.Entry(col2_frame, width=25)
        self.contact_entry.pack(anchor='w', pady=(0, 10))
        
        tk.Label(col2_frame, text="Email Address:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.email_entry = ttk.Entry(col2_frame, width=25)
        self.email_entry.pack(anchor='w', pady=(0, 10))
        
        tk.Label(col2_frame, text="Salary (Auto-generated):", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(anchor='w', pady=(5, 0))
        self.salary_entry = ttk.Entry(col2_frame, width=25, state='readonly')
        self.salary_entry.pack(anchor='w', pady=(0, 10))
        
        # Bind department change to update salary
        self.dept_var.trace('w', self.update_salary)
        
        # Column 3
        tk.Label(col3_frame, text="Photo:", bg='#f0f0f0', font=("Helvetica", 9, "bold")).pack(anchor='w', pady=(5, 0))
        photo_btn = tk.Button(col3_frame, text="Upload Photo", bg='#9C27B0', fg='white',
                              font=("Helvetica", 9, "bold"), width=18,
                              command=lambda: self.upload_attachment('photo'))
        photo_btn.pack(anchor='w', pady=(0, 4))
        self.photo_label = tk.Label(col3_frame, text="No photo selected", bg='#f0f0f0',
                                    fg='#666', font=("Helvetica", 8), wraplength=180, justify=tk.LEFT)
        self.photo_label.pack(anchor='w', pady=(0, 10))
        
        # Buttons frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=10)
        
        add_btn = tk.Button(button_frame, text="➕ Add Staff", bg='#4CAF50', fg='white',
                           font=("Helvetica", 10, "bold"), width=12, command=self.add_staff)
        add_btn.pack(side=tk.LEFT, padx=4)
        
        edit_btn = tk.Button(button_frame, text="✏️ Update", bg='#1976D2', fg='white',
                            font=("Helvetica", 10, "bold"), width=10, command=self.edit_staff)
        edit_btn.pack(side=tk.LEFT, padx=4)
        
        delete_btn = tk.Button(button_frame, text="🗑️ Delete", bg='#F44336', fg='white',
                              font=("Helvetica", 10, "bold"), width=10, command=self.delete_staff)
        delete_btn.pack(side=tk.LEFT, padx=4)
        
        clear_btn = tk.Button(button_frame, text="🧹 Clear", bg='#FF9800', fg='white',
                             font=("Helvetica", 10, "bold"), width=10, command=self.clear_form)
        clear_btn.pack(side=tk.LEFT, padx=4)
        
        back_btn = tk.Button(button_frame, text="🔙 Back", bg='#9E9E9E', fg='white',
                            font=("Helvetica", 10, "bold"), width=10, command=self.go_back)
        back_btn.pack(side=tk.LEFT, padx=4)
        
        main_page_btn = tk.Button(button_frame, text="🏠 Main Page", bg='#1a5490', fg='white',
                                font=("Helvetica", 10, "bold"), width=13, command=self.go_to_main_page)
        main_page_btn.pack(side=tk.LEFT, padx=4)
        
        # Data grid frame
        grid_frame = tk.LabelFrame(main_frame, text="Staff List", bg='#f0f0f0', font=("Helvetica", 10, "bold"))
        grid_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Create Treeview
        columns = ('ID', 'Name', 'Gender', 'Department', 'Address', 'Contact', 'Email', 'Salary')
        self.tree = ttk.Treeview(grid_frame, columns=columns, height=10, show='headings')
        
        # Define column headings and widths
        widths = [50, 100, 60, 90, 120, 100, 120, 70]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width)
        
        # Scrollbars
        scrollbar_y = ttk.Scrollbar(grid_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(grid_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        # Pack treeview and scrollbars
        self.tree.grid(row=0, column=0, sticky='nsew')
        scrollbar_y.grid(row=0, column=1, sticky='ns')
        scrollbar_x.grid(row=1, column=0, sticky='ew')
        
        grid_frame.grid_rowconfigure(0, weight=1)
        grid_frame.grid_columnconfigure(0, weight=1)
        
        # Bind double-click to load data
        self.tree.bind('<Double-1>', self.load_selected_staff)
        
        # Load existing staff
        self.load_staff()
    
    def update_salary(self, *args):
        """Update salary based on department"""
        dept = self.dept_var.get()
        salary = DatabaseOperations.get_salary_for_department(dept)
        self.salary_entry.config(state='normal')
        self.salary_entry.delete(0, tk.END)
        if salary:
            self.salary_entry.insert(0, str(salary))
        self.salary_entry.config(state='readonly')
    
    def upload_attachment(self, attachment_type):
        """Load a staff photo from disk and keep it ready to save."""
        file_path = filedialog.askopenfilename(
            title='Select Staff Photo',
            filetypes=[
                ("Supported files", "*.jpg *.jpeg *.png *.pdf"),
                ("Image files", "*.jpg *.jpeg *.png"),
                ("PDF files", "*.pdf"),
                ("All files", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        try:
            with open(file_path, 'rb') as selected_file:
                data = selected_file.read()
        except OSError as error:
            messagebox.showerror("Error", f"Could not read selected file: {error}")
            return
        
        self.photo_data = data
        self.photo_label.config(text=os.path.basename(file_path))
    
    def attachments_available(self):
        """Check that a staff photo has been selected."""
        return bool(self.photo_data)
    
    def reset_attachment_labels(self):
        """Clear attachment data and labels."""
        self.photo_data = None
        self.photo_label.config(text="No photo selected")
    
    def set_attachment_labels_from_staff(self, staff_data):
        """Show whether the selected staff member has saved attachments."""
        self.photo_data = staff_data[2]
        self.photo_label.config(
            text="Photo saved in database" if self.photo_data else "No photo selected"
        )
    
    def add_staff(self):
        """Add new staff member"""
        name = self.name_entry.get().strip()
        gender = self.gender_var.get()
        department = self.dept_var.get()
        address = self.address_entry.get().strip()
        contact = self.contact_entry.get().strip()
        email = self.email_entry.get().strip()
        
        if not all([name, gender, department, address, contact, email]):
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        if not self.attachments_available():
            messagebox.showerror("Error", "Please upload a staff photo!")
            return
        
        success, message = DatabaseOperations.create_staff(
            name, gender, department, address, contact, email,
            self.photo_data
        )
        
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.load_staff()
        else:
            messagebox.showerror("Error", message)
    
    def edit_staff(self):
        """Edit selected staff member"""
        staff_id = self.staff_id_entry.get().strip()
        name = self.name_entry.get().strip()
        gender = self.gender_var.get()
        department = self.dept_var.get()
        address = self.address_entry.get().strip()
        contact = self.contact_entry.get().strip()
        email = self.email_entry.get().strip()
        
        if not all([staff_id, name, gender, department, address, contact, email]):
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        if not self.attachments_available():
            messagebox.showerror("Error", "Please upload a staff photo!")
            return
        
        success, message = DatabaseOperations.update_staff(
            staff_id, name, gender, department, address, contact, email,
            self.photo_data
        )
        
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.load_staff()
        else:
            messagebox.showerror("Error", message)
    
    def delete_staff(self):
        """Delete selected staff member"""
        staff_id = self.staff_id_entry.get().strip()
        
        if not staff_id:
            messagebox.showerror("Error", "Please select a staff member to delete!")
            return
        
        if messagebox.askyesno("Confirm", f"Delete staff member {staff_id}?"):
            success, message = DatabaseOperations.delete_staff(staff_id)
            
            if success:
                messagebox.showinfo("Success", message)
                self.clear_form()
                self.load_staff()
            else:
                messagebox.showerror("Error", message)
    
    def clear_form(self):
        """Clear form fields"""
        self.staff_id_entry.config(state='normal')
        self.staff_id_entry.delete(0, tk.END)
        self.staff_id_entry.config(state='readonly')
        self.name_entry.delete(0, tk.END)
        self.gender_var.set('')
        self.dept_var.set('')
        self.address_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.salary_entry.config(state='normal')
        self.salary_entry.delete(0, tk.END)
        self.salary_entry.config(state='readonly')
        self.reset_attachment_labels()
    
    def load_staff(self):
        """Load all staff to treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load from database
        staff_list = DatabaseOperations.get_all_staff()
        
        for staff in staff_list:
            # Extract relevant columns for display
            values = (staff[0], staff[1], staff[3], staff[4], staff[5], staff[6], staff[7], staff[8])
            self.tree.insert('', tk.END, values=values)
    
    def search_staff(self, event=None):
        """Search staff by name"""
        search_term = self.search_entry.get().strip()
        
        if not search_term:
            self.load_staff()
            return
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load matching staff
        staff_list = DatabaseOperations.search_staff_by_name(search_term)
        
        if not staff_list:
            messagebox.showinfo("No Results", f"No staff found matching '{search_term}'")
            self.load_staff()
            return
        
        for staff in staff_list:
            values = (staff[0], staff[1], staff[3], staff[4], staff[5], staff[6], staff[7], staff[8])
            self.tree.insert('', tk.END, values=values)
    
    def clear_search(self):
        """Clear search and reload staff"""
        self.search_entry.delete(0, tk.END)
        self.load_staff()
    
    def load_selected_staff(self, event):
        """Load selected staff to form"""
        selection = self.tree.selection()
        if not selection:
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        
        # Get full staff data from database
        staff_data = DatabaseOperations.get_staff(values[0])
        
        if staff_data:
            self.staff_id_entry.config(state='normal')
            self.staff_id_entry.delete(0, tk.END)
            self.staff_id_entry.insert(0, staff_data[0])
            self.staff_id_entry.config(state='readonly')
            
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, staff_data[1])
            
            self.gender_var.set(staff_data[3] if staff_data[3] else '')
            self.dept_var.set(staff_data[4] if staff_data[4] else '')
            
            self.address_entry.delete(0, tk.END)
            self.address_entry.insert(0, staff_data[5] if staff_data[5] else '')
            
            self.contact_entry.delete(0, tk.END)
            self.contact_entry.insert(0, staff_data[6] if staff_data[6] else '')
            
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, staff_data[7] if staff_data[7] else '')
            
            self.set_attachment_labels_from_staff(staff_data)

    def go_back(self):
        """Return to Admin Menu"""
        self.destroy()

    def go_to_main_page(self):
        """Return directly to Main Page (Login)"""
        if messagebox.askyesno("Main Page", "Return to Main Page (Login)?"):
            self.destroy()
            if self.master and self.master.winfo_exists():
                self.master.destroy()
            import main
            app = main.LoginWindow()
            app.mainloop()
