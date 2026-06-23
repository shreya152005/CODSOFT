import random
import string
from tkinter import *
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than 0!")
            return

        strength = strength_var.get()

        if strength == "Easy":
            characters = string.ascii_letters

        elif strength == "Medium":
            characters = string.ascii_letters + string.digits

        else:
            characters = (
                string.ascii_letters +
                string.digits +
                string.punctuation
            )

        password = ''.join(
            random.choice(characters)
            for _ in range(length)
        )

        result_var.set(password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def copy_password():
    password = result_var.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Generate a password first!")

# ---------------- WINDOW ----------------

root = Tk()
root.title("Password Generator")
root.geometry("500x450")
root.resizable(False, False)
root.configure(bg="#1E1E2E")

# ---------------- HEADING ----------------

Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 22, "bold"),
    bg="#1E1E2E",
    fg="#89B4FA"
).pack(pady=15)

# ---------------- LENGTH INPUT ----------------

Label(
    root,
    text="Enter Password Length",
    font=("Arial", 12),
    bg="#1E1E2E",
    fg="white"
).pack()

length_entry = Entry(
    root,
    font=("Arial", 14),
    justify="center",
    width=15
)
length_entry.pack(pady=10)

# ---------------- STRENGTH ----------------

Label(
    root,
    text="Choose Password Strength",
    font=("Arial", 12),
    bg="#1E1E2E",
    fg="white"
).pack()

strength_var = StringVar()
strength_var.set("Strong")

strength_menu = OptionMenu(
    root,
    strength_var,
    "Easy",
    "Medium",
    "Strong"
)

strength_menu.config(
    bg="#A6E3A1",
    font=("Arial", 11)
)

strength_menu.pack(pady=10)

# ---------------- GENERATE BUTTON ----------------

Button(
    root,
    text="Generate Password",
    font=("Arial", 13, "bold"),
    bg="#89B4FA",
    fg="black",
    width=18,
    command=generate_password
).pack(pady=15)

# ---------------- RESULT ----------------

Label(
    root,
    text="Generated Password",
    font=("Arial", 12),
    bg="#1E1E2E",
    fg="white"
).pack()

result_var = StringVar()

result_entry = Entry(
    root,
    textvariable=result_var,
    font=("Consolas", 14),
    justify="center",
    width=30,
    bg="#313244",
    fg="white"
)
result_entry.pack(pady=10)

# ---------------- COPY BUTTON ----------------

Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#F9E2AF",
    fg="black",
    width=15,
    command=copy_password
).pack(pady=10)

# ---------------- INFO SECTION ----------------

info = Label(
    root,
    text="""
Easy   → Letters only
Medium → Letters + Numbers
Strong → Letters + Numbers + Symbols
""",
    font=("Arial", 10),
    bg="#1E1E2E",
    fg="#BAC2DE"
)

info.pack(pady=15)

# ---------------- FOOTER ----------------

Label(
    root,
    text="CodSoft Python Internship Project",
    bg="#1E1E2E",
    fg="gray",
    font=("Arial", 10)
).pack(side=BOTTOM, pady=10)

root.mainloop()