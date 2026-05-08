import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import secrets
import string
import pyperclip
import re

class AdvancedPasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Character sets
        self.lowercase_chars = string.ascii_lowercase
        self.uppercase_chars = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.ambiguous_chars = "0O1lI"
        
        self.setup_gui()
        
    def setup_gui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🔐 Advanced Password Generator", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Length settings
        ttk.Label(main_frame, text="Password Length:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.length_var = tk.IntVar(value=16)
        length_spinbox = ttk.Spinbox(main_frame, from_=4, to=128, width=10, 
                                   textvariable=self.length_var)
        length_spinbox.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Character type checkboxes
        char_frame = ttk.LabelFrame(main_frame, text="Character Types", padding="10")
        char_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        char_frame.columnconfigure(1, weight=1)
        
        self.lower_var = tk.BooleanVar(value=True)
        self.upper_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(char_frame, text="Lowercase (a-z)", variable=self.lower_var).grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(char_frame, text="Uppercase (A-Z)", variable=self.upper_var).grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(char_frame, text="Numbers (0-9)", variable=self.digits_var).grid(row=2, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(char_frame, text="Symbols", variable=self.symbols_var).grid(row=3, column=0, sticky=tk.W, pady=2)
        
        # Complexity rules
        rules_frame = ttk.LabelFrame(main_frame, text="Security Rules", padding="10")
        rules_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        self.no_ambiguous_var = tk.BooleanVar(value=True)
        self.no_consecutive_var = tk.BooleanVar(value=True)
        self.min_complexity_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(rules_frame, text="Avoid ambiguous chars (0,O,1,l,I)", 
                       variable=self.no_ambiguous_var).grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(rules_frame, text="No consecutive identical chars", 
                       variable=self.no_consecutive_var).grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(rules_frame, text="Ensure minimum complexity", 
                       variable=self.min_complexity_var).grid(row=2, column=0, sticky=tk.W, pady=2)
        
        # Exclude characters
        exclude_frame = ttk.LabelFrame(main_frame, text="Exclude Characters", padding="10")
        exclude_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(exclude_frame, text="Custom exclude:").grid(row=0, column=0, sticky=tk.W)
        self.exclude_var = tk.StringVar()
        exclude_entry = ttk.Entry(exclude_frame, textvariable=self.exclude_var, width=30)
        exclude_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))
        exclude_frame.columnconfigure(1, weight=1)
        
        # Generate button
        self.generate_btn = ttk.Button(main_frame, text="Generate Password", 
                                     command=self.generate_password, style="Accent.TButton")
        self.generate_btn.grid(row=5, column=0, columnspan=3, pady=20)
        
        # Password display
        display_frame = ttk.LabelFrame(main_frame, text="Generated Password", padding="10")
        display_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        self.password_text = scrolledtext.ScrolledText(display_frame, height=4, wrap=tk.WORD, 
                                                     font=("Consolas", 12), state=tk.DISABLED)
        self.password_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Buttons frame
        btn_frame = ttk.Frame(display_frame)
        btn_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Button(btn_frame, text="Copy to Clipboard", 
                  command=self.copy_to_clipboard).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(btn_frame, text="Generate New", 
                  command=self.generate_password).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Clear", 
                  command=self.clear_password).grid(row=0, column=2)
        
        # Strength indicator
        self.strength_label = ttk.Label(main_frame, text="Password Strength: Not generated", 
                                      font=("Arial", 10, "bold"))
        self.strength_label.grid(row=7, column=0, columnspan=3, pady=10)
        
        # Bind Enter key to generate
        self.root.bind('<Return>', lambda e: self.generate_password())
        
    def get_character_set(self):
        """Get the active character set based on selections"""
        charset = ""
        if self.lower_var.get():
            charset += self.lowercase_chars
        if self.upper_var.get():
            charset += self.uppercase_chars
        if self.digits_var.get():
            charset += self.digits
        if self.symbols_var.get():
            charset += self.symbols
        
        # Remove excluded characters
        exclude = self.exclude_var.get()
        charset = ''.join(char for char in charset if char not in exclude)
        
        # Remove ambiguous characters if selected
        if self.no_ambiguous_var.get():
            charset = ''.join(char for char in charset if char not in self.ambiguous_chars)
        
        return charset
    
    def enforce_security_rules(self, password):
        """Enforce security rules - FIXED VERSION"""
        if self.no_consecutive_var.get():
            # No consecutive identical characters
            if re.search(r'(.)\1', password):
                return False
        
        if self.min_complexity_var.get():
            has_lower = bool(re.search(r'[a-z]', password))
            has_upper = bool(re.search(r'[A-Z]', password))
            has_digit = bool(re.search(r'\d', password))
            has_symbol = bool(re.search(r'[!@#$%^&*()_+\-=\$\${}|;:,.<>?]', password))
            
            # Ensure at least 3 out of 4 character types
            types_count = sum([1 if has_lower else 0, 1 if has_upper else 0, 
                             1 if has_digit else 0, 1 if has_symbol else 0])
            if types_count < 3:
                return False
        
        return True
    
    def generate_password(self):
        """Generate a secure password"""
        charset = self.get_character_set()
        
        if not charset:
            messagebox.showerror("Error", "Please select at least one character type!")
            return
        
        attempts = 0
        max_attempts = 50
        
        while attempts < max_attempts:
            # Use secrets for cryptographically secure random generation
            password = ''.join(secrets.choice(charset) for _ in range(self.length_var.get()))
            
            # Check security rules
            if self.enforce_security_rules(password):
                self.display_password(password)
                self.update_strength(password)
                return
        
        # If we couldn't generate a password meeting all criteria, show the best attempt
        password = ''.join(secrets.choice(charset) for _ in range(self.length_var.get()))
        self.display_password(password)
        self.update_strength(password)
    
    def display_password(self, password):
        """Display password in the text area"""
        self.password_text.config(state=tk.NORMAL)
        self.password_text.delete(1.0, tk.END)
        self.password_text.insert(1.0, password)
        self.password_text.config(state=tk.DISABLED)
    
    def update_strength(self, password):
        """Update password strength indicator"""
        length = len(password)
        has_lower = bool(re.search(r'[a-z]', password))
        has_upper = bool(re.search(r'[A-Z]', password))
        has_digit = bool(re.search(r'\d', password))
        has_symbol = bool(re.search(r'[!@#$%^&*()_+\-=\$\${}|;:,.<>?]', password))
        
        strength_score = 0
        if length >= 12: strength_score += 1
        if length >= 16: strength_score += 1
        if has_lower: strength_score += 1
        if has_upper: strength_score += 1
        if has_digit: strength_score += 1
        if has_symbol: strength_score += 1
        
        colors = {0: "red", 1: "#ff6600", 2: "#ffaa00", 3: "#aaff00", 4: "#66ff00", 5: "green", 6: "#00ff00"}
        labels = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong", "Excellent"]
        
        strength_text = f"Password Strength: {labels[min(strength_score, 6)]}"
        self.strength_label.config(text=strength_text, foreground=colors[min(strength_score, 6)])
    
    def copy_to_clipboard(self):
        """Copy password to clipboard"""
        try:
            self.password_text.config(state=tk.NORMAL)
            password = self.password_text.get(1.0, tk.END).strip()
            self.password_text.config(state=tk.DISABLED)
            
            if password:
                pyperclip.copy(password)
                messagebox.showinfo("Success", "Password copied to clipboard!")
            else:
                messagebox.showwarning("Warning", "No password to copy!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy to clipboard: {str(e)}")
    
    def clear_password(self):
        """Clear the password display"""
        self.password_text.config(state=tk.NORMAL)
        self.password_text.delete(1.0, tk.END)
        self.password_text.config(state=tk.DISABLED)
        self.strength_label.config(text="Password Strength: Not generated", foreground="black")

def main():
    root = tk.Tk()
    app = AdvancedPasswordGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()