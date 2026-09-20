import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from db_operations import DatabaseOperations
from app_config import APP_NAME

class ViewPackagesWindow(tk.Toplevel):
    """View Packages Window for Customers"""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title(f"{APP_NAME} | Available Packages")
        self.geometry("900x600")
        
        self.configure(bg='#f0f0f0')
        
        # Main frame
        main_frame = tk.Frame(self, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=16, weight="bold")
        title_label = tk.Label(main_frame, text=f"{APP_NAME} | Available Packages", 
                              font=title_font, bg='#f0f0f0', fg='#1a5490')
        title_label.pack(pady=10)
        
        # Search frame
        search_frame = tk.Frame(main_frame, bg='#f0f0f0')
        search_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(search_frame, text="Search Package:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind('<KeyRelease>', self.search_packages)
        
        search_btn = tk.Button(search_frame, text="🔍 Search", bg='#1976D2', fg='white',
                              font=("Helvetica", 10, "bold"), width=10, command=self.search_packages)
        search_btn.pack(side=tk.LEFT, padx=4)
        
        clear_btn = tk.Button(search_frame, text="🧹 Clear", bg='#FF9800', fg='white',
                             font=("Helvetica", 10, "bold"), width=10, command=self.clear_search)
        clear_btn.pack(side=tk.LEFT, padx=4)
        
        back_btn = tk.Button(search_frame, text="🔙 Back", bg='#9E9E9E', fg='white',
                            font=("Helvetica", 10, "bold"), width=10, command=self.go_back)
        back_btn.pack(side=tk.LEFT, padx=4)
        
        main_page_btn = tk.Button(search_frame, text="🏠 Main Page", bg='#1a5490', fg='white',
                                font=("Helvetica", 10, "bold"), width=13, command=self.go_to_main_page)
        main_page_btn.pack(side=tk.LEFT, padx=4)
        
        # Data grid frame
        grid_frame = tk.Frame(main_frame, bg='#f0f0f0')
        grid_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Create Treeview
        columns = ('ID', 'Name', 'Cost per Person (Rs.)', 'Description', 'Complementary')
        self.tree = ttk.Treeview(grid_frame, columns=columns, height=18, show='headings')
        
        # Define column headings and widths
        self.tree.heading('ID', text='ID')
        self.tree.column('ID', width=60)
        
        self.tree.heading('Name', text='Package Name')
        self.tree.column('Name', width=150)
        
        self.tree.heading('Cost per Person (Rs.)', text='Cost per Person (Rs.)')
        self.tree.column('Cost per Person (Rs.)', width=150)
        
        self.tree.heading('Description', text='Description')
        self.tree.column('Description', width=250)
        
        self.tree.heading('Complementary', text='Complementary')
        self.tree.column('Complementary', width=150)
        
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
        
        # Load all packages
        self.load_packages()
    
    def load_packages(self):
        """Load all packages to treeview"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        packages = DatabaseOperations.get_all_packages()
        for pkg in packages:
            self.tree.insert('', tk.END, values=pkg)
    
    def search_packages(self, event=None):
        """Search packages by name"""
        search_term = self.search_entry.get().strip()
        
        if not search_term:
            self.load_packages()
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        packages = DatabaseOperations.search_packages(search_term)
        
        if not packages:
            messagebox.showinfo("No Results", f"No packages found matching '{search_term}'")
            self.load_packages()
            return
        
        for pkg in packages:
            self.tree.insert('', tk.END, values=pkg)
    
    def clear_search(self):
        """Clear search and reload packages"""
        self.search_entry.delete(0, tk.END)
        self.load_packages()

    def go_back(self):
        """Return to Customer Menu"""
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
