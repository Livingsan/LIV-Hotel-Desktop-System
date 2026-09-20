import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkFont
from db_operations import DatabaseOperations
from app_config import APP_NAME

class SettingsWindow(tk.Toplevel):
    """Settings and Preferences Window"""
    
    def __init__(self, parent, username):
        super().__init__(parent)
        self.username = username
        
        self.title(f"{APP_NAME} | Settings")
        self.geometry("560x400")
        self.resizable(False, False)
        
        self.configure(bg='#f0f0f0')
        
        # Main frame
        main_frame = tk.Frame(self, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_font = tkFont.Font(family="Helvetica", size=16, weight="bold")
        title_label = tk.Label(main_frame, text=f"{APP_NAME} | Settings & Preferences", 
                              font=title_font, bg='#f0f0f0', fg='#1a5490')
        title_label.pack(pady=(0, 15))
        
        # Get current settings
        current_language, current_theme, current_notifications = DatabaseOperations.get_settings(username)
        
        # Settings frame
        settings_frame = tk.LabelFrame(main_frame, text="Application Settings", 
                                       bg='#f0f0f0', font=("Helvetica", 10, "bold"))
        settings_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Language setting
        lang_frame = tk.Frame(settings_frame, bg='#f0f0f0')
        lang_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(lang_frame, text="Language:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.language_var = tk.StringVar(value=current_language)
        lang_combo = ttk.Combobox(lang_frame, textvariable=self.language_var, width=20, state='readonly')
        lang_combo['values'] = ('English', 'Sinhala', 'Tamil', 'Spanish', 'French', 'German', 'Chinese')
        lang_combo.pack(side=tk.LEFT, padx=5)
        
        # Theme setting
        theme_frame = tk.Frame(settings_frame, bg='#f0f0f0')
        theme_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(theme_frame, text="Theme:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.theme_var = tk.StringVar(value=current_theme)
        theme_combo = ttk.Combobox(theme_frame, textvariable=self.theme_var, width=20, state='readonly')
        theme_combo['values'] = ('Light', 'Dark', 'Blue')
        theme_combo.pack(side=tk.LEFT, padx=5)
        
        # Notifications setting
        notif_frame = tk.Frame(settings_frame, bg='#f0f0f0')
        notif_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(notif_frame, text="Notifications:", bg='#f0f0f0', font=("Helvetica", 10, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.notif_var = tk.BooleanVar(value=bool(current_notifications))
        ttk.Checkbutton(notif_frame, text="Enable Notifications", variable=self.notif_var).pack(side=tk.LEFT, padx=5)
        
        # Buttons frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=15)
        
        save_btn = tk.Button(button_frame, text="💾 Save", bg='#4CAF50', fg='white',
                            font=("Helvetica", 10, "bold"), width=10, command=self.save_settings)
        save_btn.pack(side=tk.LEFT, padx=3)
        
        reset_btn = tk.Button(button_frame, text="🧹 Reset", bg='#FF9800', fg='white',
                             font=("Helvetica", 10, "bold"), width=10, command=self.reset_to_default)
        reset_btn.pack(side=tk.LEFT, padx=3)
        
        back_btn = tk.Button(button_frame, text="🔙 Back", bg='#9E9E9E', fg='white',
                            font=("Helvetica", 10, "bold"), width=10, command=self.go_back)
        back_btn.pack(side=tk.LEFT, padx=3)
        
        main_page_btn = tk.Button(button_frame, text="🏠 Main Page", bg='#1a5490', fg='white',
                                font=("Helvetica", 10, "bold"), width=12, command=self.go_to_main_page)
        main_page_btn.pack(side=tk.LEFT, padx=3)
        
        # Info label
        info_label = tk.Label(main_frame, text="Note: Settings are saved to the database and will be restored when you login next time.",
                             bg='#f0f0f0', fg='#666', font=("Helvetica", 9, "italic"))
        info_label.pack(pady=5)
    
    def save_settings(self):
        """Save settings to database"""
        language = self.language_var.get()
        theme = self.theme_var.get()
        notifications = self.notif_var.get()
        
        success, message = DatabaseOperations.save_settings(
            self.username, language, theme, notifications
        )
        
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def reset_to_default(self):
        """Reset to default settings"""
        self.language_var.set('English')
        self.theme_var.set('Light')
        self.notif_var.set(True)
        
        messagebox.showinfo("Reset", "Settings reset to default. Click 'Save Settings' to apply.")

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
