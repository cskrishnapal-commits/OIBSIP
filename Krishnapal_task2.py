
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Calculate BMI
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and Height must be greater than 0.")
            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}"
        )

        save_history(weight, height, bmi, category)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Save history
def save_history(weight, height, bmi, category):
    with open("bmi_history.txt", "a") as file:
        file.write(
            f"{datetime.now()} | Weight: {weight} kg | Height: {height} m | BMI: {bmi:.2f} | {category}\n"
        )

# View history
def view_history():
    try:
        with open("bmi_history.txt", "r") as file:
            history = file.read()

        history_window = tk.Toplevel(root)
        history_window.title("BMI History")

        text = tk.Text(history_window, width=80, height=20)
        text.pack()
        text.insert(tk.END, history)

    except FileNotFoundError:
        messagebox.showinfo("History", "No history found.")

# Clear fields
def clear_fields():
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="")

# Main Window
root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("400x400")

tk.Label(root, text="Advanced BMI Calculator",
         font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (m)").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(root,
          text="Calculate BMI",
          command=calculate_bmi).pack(pady=10)

tk.Button(root,
          text="View History",
          command=view_history).pack(pady=5)

tk.Button(root,
          text="Clear",
          command=clear_fields).pack(pady=5)

result_label = tk.Label(root,
                        text="",
                        font=("Arial", 14))
result_label.pack(pady=20)

root.mainloop()