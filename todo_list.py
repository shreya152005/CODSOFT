from tkinter import *
from tkinter import messagebox

tasks = []

def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        tasks.append(task)
        task_listbox.insert(END, task)
        task_entry.delete(0, END)

def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def mark_done():
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)

        if not task.startswith("✓ "):
            task_listbox.delete(selected)
            task_listbox.insert(selected, "✓ " + task)
            task_listbox.itemconfig(selected, fg="green")

    except:
        messagebox.showwarning("Warning", "Select a task!")

root = Tk()
root.title("To-Do List")
root.geometry("500x550")
root.resizable(False, False)

# Background Color
root.configure(bg="#E8F6F3")

# Heading
heading = Label(
    root,
    text="MY TO-DO LIST",
    font=("Arial", 22, "bold"),
    bg="#E8F6F3",
    fg="#2E4053"
)
heading.pack(pady=15)

# Frame for Entry
entry_frame = Frame(root, bg="#E8F6F3")
entry_frame.pack(pady=10)

task_entry = Entry(
    entry_frame,
    width=30,
    font=("Arial", 14)
)
task_entry.grid(row=0, column=0, padx=10)

add_btn = Button(
    entry_frame,
    text="Add Task",
    font=("Arial", 11, "bold"),
    bg="#5DADE2",
    fg="white",
    command=add_task
)
add_btn.grid(row=0, column=1)

# Listbox
task_listbox = Listbox(
    root,
    width=40,
    height=15,
    font=("Arial", 13),
    bg="white",
    selectbackground="#AED6F1"
)
task_listbox.pack(pady=20)

# Buttons Frame
button_frame = Frame(root, bg="#E8F6F3")
button_frame.pack()

done_btn = Button(
    button_frame,
    text="Mark Done",
    width=12,
    font=("Arial", 11, "bold"),
    bg="#58D68D",
    fg="white",
    command=mark_done
)
done_btn.grid(row=0, column=0, padx=10)

delete_btn = Button(
    button_frame,
    text="Delete Task",
    width=12,
    font=("Arial", 11, "bold"),
    bg="#EC7063",
    fg="white",
    command=delete_task
)
delete_btn.grid(row=0, column=1, padx=10)

# Footer
footer = Label(
    root,
    text="CodSoft Internship Project",
    font=("Arial", 10),
    bg="#E8F6F3",
    fg="gray"
)
footer.pack(side=BOTTOM, pady=10)

root.mainloop()