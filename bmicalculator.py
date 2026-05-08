import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime
import os

class EasyBMICalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator - Easy Mode!")
        self.root.geometry("500x500")
        self.data_file = "bmi_history.json"
        self.user_data = self.load_data()
        self.setup_ui()
    
    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.user_data, f, indent=2)
    
    def setup_ui(self):
        # Title
        ttk.Label(self.root, text="📊 BMI Calculator", 
                 font=('Arial', 20, 'bold')).pack(pady=20)
        
        # Name
        ttk.Label(self.root, text="👤 Name:").pack(pady=(0,5))
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(self.root, textvariable=self.name_var, width=30, font=('Arial', 12))
        name_entry.pack(pady=5)
        name_entry.focus()  # Auto-focus
        
        # Weight
        ttk.Label(self.root, text="⚖️  Weight (kg):").pack(pady=(20,5))
        self.weight_var = tk.StringVar()
        ttk.Entry(self.root, textvariable=self.weight_var, width=30, font=('Arial', 14)).pack(pady=5)
        
        # Height
        ttk.Label(self.root, text="📏 Height (m):").pack(pady=(20,5))
        self.height_var = tk.StringVar()
        height_entry = ttk.Entry(self.root, textvariable=self.height_var, width=30, font=('Arial', 14))
        height_entry.pack(pady=5)
        
        # Big Calculate Button
        calc_btn = ttk.Button(self.root, text="🧮 CALCULATE BMI", 
                             command=self.calculate_bmi, style="Accent.TButton")
        calc_btn.pack(pady=30)
        calc_btn.configure(width=20)
        
        # Results Box
        self.result_box = tk.Text(self.root, height=6, width=50, font=('Arial', 12), state='disabled')
        self.result_box.pack(pady=20, padx=20, fill='x')
        
        ttk.Button(self.root, text="📋 View History", 
                  command=self.show_history).pack(pady=10)
    
    def calculate_bmi(self):
        try:
            name = self.name_var.get().strip() or "Anonymous"
            weight = float(self.weight_var.get() or 0)
            height = float(self.height_var.get() or 0)
            
            if weight <= 0 or height <= 0:
                messagebox.showerror("❌ Error", "Weight & Height must be > 0!\nTry: 70kg, 1.75m")
                return
            
            bmi = weight / (height ** 2)
            category = self.get_bmi_category(bmi)
            
            # Show result
            self.show_result(name, weight, height, bmi, category)
            
            # Save data
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            entry = {
                'date': timestamp, 'name': name, 
                'weight': weight, 'height': height, 
                'bmi': round(bmi, 2), 'category': category
            }
            
            if name not in self.user_data:
                self.user_data[name] = []
            self.user_data[name].append(entry)
            self.save_data()
            
        except ValueError:
            messagebox.showerror("❌ Error", "Enter NUMBERS only!\nExample: 70, 1.75")
    
    def show_result(self, name, weight, height, bmi, category):
        self.result_box.config(state='normal')
        self.result_box.delete(1.0, tk.END)
        
        result = f"""
🎯 RESULTS for {name.upper()}:

Weight: {weight} kg
Height: {height}m  
BMI: {bmi:.2f}

🏷️  CATEGORY: {category}

"""
        self.result_box.insert(1.0, result)
        self.result_box.config(state='disabled')
    
    def get_bmi_category(self, bmi):
        if bmi < 18.5:
            return "🥝 UNDERWEIGHT (<18.5)"
        elif bmi < 25:
            return "✅ NORMAL (18.5-24.9)"
        elif bmi < 30:
            return "⚠️  OVERWEIGHT (25-29.9)"
        else:
            return "🚨 OBESE (30+)"
    
    def show_history(self):
        if not self.user_data:
            messagebox.showinfo("📭 History", "No data yet! Calculate some BMIs first 😊")
            return
        
        history = "📋 RECENT BMIs:\n\n"
        for name, entries in self.user_data.items():
            history += f"👤 {name}:\n"
            for entry in entries[-3:]:  # Last 3
                history += f"  {entry['date'][:16]}: {entry['bmi']} {entry['category'][:20]}...\n"
            history += "\n"
        
        messagebox.showinfo("History", history[:1000])  # Limit length

# RUN IT!
if __name__ == "__main__":
    root = tk.Tk()
    app = EasyBMICalculator(root)
    root.mainloop()