import tkinter as tk
from tkinter import messagebox
import tkinter.font as tkFont
from app_config import APP_NAME
from manage_packages import ManagePackagesWindow
from manage_staff import ManageStaffWindow
from manage_reservations import ManageReservationsWindow

class AdminMenuWindow(tk.Tk):
    """Admin Main Menu Window"""
    
    def __init__(self, username):
        super().__init__()
        self.username = username
        
        self.title(f"{APP_NAME} | Admin Dashboard")
        self.geometry("600x450")
        self.resizable(False, False)
        
        # Center window on screen
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
        # Configure styles
        self.configure(bg='#f0f0f0')
        
        # Create main frame
        main_frame = tk.Frame(self, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=18, weight="bold")
        title_label = tk.Label(main_frame, text=f"{APP_NAME} | Admin Dashboard", 
                              font=title_font, bg='#f0f0f0', fg='#1a5490')
        title_label.pack(pady=(0, 5))
        
        welcome_label = tk.Label(main_frame, text=f"Welcome, {username}!", 
                                font=("Helvetica", 12), bg='#f0f0f0', fg='#555')
        welcome_label.pack(pady=(0, 20))
        
        # Menu buttons
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.BOTH, expand=True)
        
        # Manage Packages button
        packages_btn = tk.Button(button_frame, text="📦 Manage Packages", 
                                bg='#1976D2', fg='white',
                                font=("Helvetica", 13, "bold"),
                                height=2, width=28,
                                command=self.open_manage_packages)
        packages_btn.pack(pady=8)
        
        # Manage Staff button
        staff_btn = tk.Button(button_frame, text="👥 Manage Staff", 
                             bg='#388E3C', fg='white',
                             font=("Helvetica", 13, "bold"),
                             height=2, width=28,
                             command=self.open_manage_staff)
        staff_btn.pack(pady=8)

        reservations_btn = tk.Button(button_frame, text="Manage Reservations",
                                     bg='#6A1B9A', fg='white',
                                     font=("Helvetica", 13, "bold"), height=2, width=28,
                                     command=self.open_manage_reservations)
        reservations_btn.pack(pady=8)
        
        # Action buttons frame
        act_frame = tk.Frame(button_frame, bg='#f0f0f0')
        act_frame.pack(pady=15)

        back_btn = tk.Button(act_frame, text="Back", bg='#9E9E9E', fg='white',
                             font=("Helvetica", 11, "bold"), width=12,
                             command=self.go_to_main_page)
        back_btn.pack(side=tk.LEFT, padx=5)
        
        main_page_btn = tk.Button(act_frame, text="🏠 Main Page (Login)", 
                                  bg='#1a5490', fg='white',
                                  font=("Helvetica", 11, "bold"),
                                  width=18,
                                  command=self.go_to_main_page)
        main_page_btn.pack(side=tk.LEFT, padx=5)
        
        logout_btn = tk.Button(act_frame, text="🚪 Logout", 
                              bg='#D32F2F', fg='white',
                              font=("Helvetica", 11, "bold"),
                              width=14,
                              command=self.logout)
        logout_btn.pack(side=tk.LEFT, padx=5)
    
    def open_manage_packages(self):
        """Open manage packages window"""
        self.withdraw()
        manage_window = ManagePackagesWindow(self)
        self.wait_window(manage_window)
        if self.winfo_exists():
            self.deiconify()
    
    def open_manage_staff(self):
        """Open manage staff window"""
        self.withdraw()
        manage_window = ManageStaffWindow(self)
        self.wait_window(manage_window)
        if self.winfo_exists():
            self.deiconify()

    def open_manage_reservations(self):
        """Open the administrator reservation management screen."""
        self.withdraw()
        manage_window = ManageReservationsWindow(self, self.username, is_admin=True)
        self.wait_window(manage_window)
        if self.winfo_exists():
            self.deiconify()
    
    def go_to_main_page(self):
        """Return to Main Page (Login)"""
        if messagebox.askyesno("Main Page", "Return to Main Page (Login)?"):
            self.destroy()
            import main
            app = main.LoginWindow()
            app.mainloop()
    
    def logout(self):
        """Logout user and return to Main Page"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.destroy()
            import main
            app = main.LoginWindow()
            app.mainloop()
