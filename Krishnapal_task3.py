
import tkinter as tk
from tkinter import messagebox
import random
import string

# Generate Password
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4")
            return

        characters = ""

        if upper_var.get():
            characters += string.ascii_uppercase

        if lower_var.get():
            characters += string.ascii_lowercase

        if number_var.get():
            characters += string.digits

        if symbol_var.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one character type")
            return

        password = ""

        for i in range(length):
            password += random.choice(characters)

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid password length")


# Copy Password
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard.")


# GUI
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x400")

tk.Label(root, text="Random Password Generator",
         font=("Arial",16,"bold")).pack(pady=10)

tk.Label(root, text="Password Length").pack()

length_entry = tk.Entry(root)
length_entry.pack()

upper_var = tk.BooleanVar()
lower_var = tk.BooleanVar()
number_var = tk.BooleanVar()
symbol_var = tk.BooleanVar()

tk.Checkbutton(root,text="Uppercase",variable=upper_var).pack(anchor="w")

tk.Checkbutton(root,text="Lowercase",variable=lower_var).pack(anchor="w")

tk.Checkbutton(root,text="Numbers",variable=number_var).pack(anchor="w")

tk.Checkbutton(root,text="Symbols",variable=symbol_var).pack(anchor="w")

tk.Button(root,
          text="Generate Password",
          command=generate_password).pack(pady=10)

password_entry = tk.Entry(root,width=35,font=("Arial",12))
password_entry.pack()

tk.Button(root,
          text="Copy Password",
          command=copy_password).pack(pady=10)

root.mainloop()