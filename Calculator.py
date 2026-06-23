from tkinter import *
from math import sqrt

history = []

def button_click(value):
    current = display.get()
    display.delete(0, END)
    display.insert(END, current + str(value))

def clear_display():
    display.delete(0, END)

def delete_last():
    current = display.get()
    display.delete(0, END)
    display.insert(0, current[:-1])

def calculate():
    try:
        expression = display.get()
        result = eval(expression)

        history.append(f"{expression} = {result}")
        history_box.insert(END, f"{expression} = {result}")

        display.delete(0, END)
        display.insert(0, result)

    except:
        display.delete(0, END)
        display.insert(0, "Error")

def square_number():
    try:
        num = float(display.get())
        result = num ** 2

        history.append(f"{num}² = {result}")
        history_box.insert(END, f"{num}² = {result}")

        display.delete(0, END)
        display.insert(0, result)

    except:
        display.delete(0, END)
        display.insert(0, "Error")

def square_root():
    try:
        num = float(display.get())
        result = sqrt(num)

        history.append(f"√{num} = {result}")
        history_box.insert(END, f"√{num} = {result}")

        display.delete(0, END)
        display.insert(0, result)

    except:
        display.delete(0, END)
        display.insert(0, "Error")

def percentage():
    try:
        num = float(display.get())
        result = num / 100

        history.append(f"{num}% = {result}")
        history_box.insert(END, f"{num}% = {result}")

        display.delete(0, END)
        display.insert(0, result)

    except:
        display.delete(0, END)
        display.insert(0, "Error")

def clear_history():
    history_box.delete(0, END)
    history.clear()

# ---------------- WINDOW ----------------

root = Tk()
root.title("Advanced Calculator")
root.geometry("420x650")
root.resizable(False, False)
root.configure(bg="#1E1E2E")

# ---------------- TITLE ----------------

Label(
    root,
    text="ADVANCED CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#1E1E2E",
    fg="#89B4FA"
).pack(pady=10)

# ---------------- DISPLAY ----------------

display = Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bg="#313244",
    fg="white",
    bd=5
)
display.pack(fill=X, padx=15, pady=10, ipady=10)

# ---------------- BUTTONS ----------------

frame = Frame(root, bg="#1E1E2E")
frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in buttons:
    row_frame = Frame(frame, bg="#1E1E2E")
    row_frame.pack()

    for btn in row:

        if btn == "=":
            Button(
                row_frame,
                text=btn,
                width=5,
                height=2,
                font=("Arial", 16, "bold"),
                bg="#A6E3A1",
                command=calculate
            ).pack(side=LEFT, padx=5, pady=5)

        elif btn in ["+", "-", "*", "/"]:
            Button(
                row_frame,
                text=btn,
                width=5,
                height=2,
                font=("Arial", 16, "bold"),
                bg="#F9E2AF",
                command=lambda x=btn: button_click(x)
            ).pack(side=LEFT, padx=5, pady=5)

        else:
            Button(
                row_frame,
                text=btn,
                width=5,
                height=2,
                font=("Arial", 16, "bold"),
                bg="#89B4FA",
                command=lambda x=btn: button_click(x)
            ).pack(side=LEFT, padx=5, pady=5)

# ---------------- EXTRA FEATURES ----------------

extra_frame = Frame(root, bg="#1E1E2E")
extra_frame.pack(pady=10)

Button(
    extra_frame,
    text="√",
    width=8,
    bg="#94E2D5",
    font=("Arial", 12, "bold"),
    command=square_root
).grid(row=0, column=0, padx=5)

Button(
    extra_frame,
    text="x²",
    width=8,
    bg="#CBA6F7",
    font=("Arial", 12, "bold"),
    command=square_number
).grid(row=0, column=1, padx=5)

Button(
    extra_frame,
    text="%",
    width=8,
    bg="#FAB387",
    font=("Arial", 12, "bold"),
    command=percentage
).grid(row=0, column=2, padx=5)

# ---------------- CONTROL BUTTONS ----------------

control_frame = Frame(root, bg="#1E1E2E")
control_frame.pack(pady=10)

Button(
    control_frame,
    text="Clear",
    width=10,
    bg="#F38BA8",
    fg="white",
    font=("Arial", 12, "bold"),
    command=clear_display
).grid(row=0, column=0, padx=5)

Button(
    control_frame,
    text="Backspace",
    width=10,
    bg="#FAB387",
    fg="white",
    font=("Arial", 12, "bold"),
    command=delete_last
).grid(row=0, column=1, padx=5)

# ---------------- HISTORY ----------------

Label(
    root,
    text="Calculation History",
    font=("Arial", 14, "bold"),
    bg="#1E1E2E",
    fg="white"
).pack(pady=5)

history_box = Listbox(
    root,
    height=8,
    width=45,
    bg="#313244",
    fg="white",
    font=("Arial", 10)
)
history_box.pack(pady=5)

Button(
    root,
    text="Clear History",
    bg="#F38BA8",
    fg="white",
    font=("Arial", 11, "bold"),
    command=clear_history
).pack(pady=5)

# ---------------- FOOTER ----------------

Label(
    root,
    text="CodSoft Python Internship Project",
    bg="#1E1E2E",
    fg="gray"
).pack(side=BOTTOM, pady=10)

root.mainloop()