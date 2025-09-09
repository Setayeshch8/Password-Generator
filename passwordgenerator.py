import random
import string
import tkinter as tk
from tkinter import ttk, messagebox

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Style configuration
        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"))
        
        # Header
        header = ttk.Label(root, text="Advanced Password Generator", style="Header.TLabel")
        header.pack(pady=10)
        
        # Frame for options
        options_frame = ttk.Frame(root)
        options_frame.pack(pady=10, padx=20, fill='x')
        
        # Password length
        length_label = ttk.Label(options_frame, text="Password Length:")
        length_label.grid(row=0, column=0, sticky='w')
        
        self.length_var = tk.IntVar(value=12)
        length_spinbox = ttk.Spinbox(options_frame, from_=4, to=64, textvariable=self.length_var, width=5)
        length_spinbox.grid(row=0, column=1, sticky='w', padx=5)
        
        # Character type checkboxes
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        uppercase_cb = ttk.Checkbutton(options_frame, text="Include Uppercase (A-Z)", variable=self.uppercase_var)
        uppercase_cb.grid(row=1, column=0, columnspan=2, sticky='w', pady=2)
        
        lowercase_cb = ttk.Checkbutton(options_frame, text="Include Lowercase (a-z)", variable=self.lowercase_var)
        lowercase_cb.grid(row=2, column=0, columnspan=2, sticky='w', pady=2)
        
        numbers_cb = ttk.Checkbutton(options_frame, text="Include Numbers (0-9)", variable=self.numbers_var)
        numbers_cb.grid(row=3, column=0, columnspan=2, sticky='w', pady=2)
        
        symbols_cb = ttk.Checkbutton(options_frame, text="Include Symbols (!@#$%^&*)", variable=self.symbols_var)
        symbols_cb.grid(row=4, column=0, columnspan=2, sticky='w', pady=2)
        
        # Generate button
        generate_btn = ttk.Button(root, text="Generate Password", command=self.generate_password)
        generate_btn.pack(pady=15)
        
        # Password display
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(root, textvariable=self.password_var, font=("Courier New", 14), justify='center', state='readonly')
        password_entry.pack(fill='x', padx=20)
        
        # Copy button
        copy_btn = ttk.Button(root, text="Copy to Clipboard", command=self.copy_to_clipboard)
        copy_btn.pack(pady=10)
        
        # Strength label
        self.strength_label = ttk.Label(root, text="", font=("Segoe UI", 10, "bold"))
        self.strength_label.pack()
        
    def generate_password(self):
        length = self.length_var.get()
        use_uppercase = self.uppercase_var.get()
        use_lowercase = self.lowercase_var.get()
        use_numbers = self.numbers_var.get()
        use_symbols = self.symbols_var.get()
        
        if length < 4:
            messagebox.showerror("Error", "Password length should be at least 4.")
            return
        
        character_pool = ''
        if use_uppercase:
            character_pool += string.ascii_uppercase
        if use_lowercase:
            character_pool += string.ascii_lowercase
        if use_numbers:
            character_pool += string.digits
        if use_symbols:
            character_pool += string.punctuation
        
        if not character_pool:
            messagebox.showerror("Error", "Select at least one character type.")
            return
        
        # Ensure at least one character from each selected category
        password_chars = []
        if use_uppercase:
            password_chars.append(random.choice(string.ascii_uppercase))
        if use_lowercase:
            password_chars.append(random.choice(string.ascii_lowercase))
        if use_numbers:
            password_chars.append(random.choice(string.digits))
        if use_symbols:
            password_chars.append(random.choice(string.punctuation))
        
        remaining_length = length - len(password_chars)
        password_chars += random.choices(character_pool, k=remaining_length)
        random.shuffle(password_chars)
        
        password = ''.join(password_chars)
        self.password_var.set(password)
        self.update_strength(password)
        
    def update_strength(self, password):
        length = len(password)
        categories = 0
        if any(c.isupper() for c in password):
            categories += 1
        if any(c.islower() for c in password):
            categories += 1
        if any(c.isdigit() for c in password):
            categories += 1
        if any(c in string.punctuation for c in password):
            categories += 1
        
        # Simple strength evaluation
        if length >= 16 and categories >= 3:
            strength = "Strong"
            color = "green"
        elif length >= 10 and categories >= 2:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Weak"
            color = "red"
        
        self.strength_label.config(text=f"Password Strength: {strength}", foreground=color)
        
    def copy_to_clipboard(self):
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No password to copy.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()