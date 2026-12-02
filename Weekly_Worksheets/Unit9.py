# Unit 9 Consolidate - Task 1
# A simple GUI task list using Tkinter.

import tkinter as tk
from tkinter import messagebox


def add_task():
    """Add the text from the entry box to the task list."""
    task = task_entry.get().strip()

    if not task:
        messagebox.showwarning("Missing task", "Please enter a task.")
        return

    task_list.insert(tk.END, task)
    task_entry.delete(0, tk.END)


def delete_task():
    """Delete the selected task from the list."""
    selected = task_list.curselection()

    if not selected:
        messagebox.showinfo("Select task", "Please select a task to delete.")
        return

    task_list.delete(selected[0])


# Create the main application window.
window = tk.Tk()
window.title("Simple Task List")
window.geometry("420x420")
window.resizable(False, False)

heading = tk.Label(window, text="My Task List", font=("Arial", 18, "bold"))
heading.pack(pady=15)

task_entry = tk.Entry(window, width=38, font=("Arial", 11))
task_entry.pack(pady=8)

add_button = tk.Button(window, text="Add Task", width=18, command=add_task)
add_button.pack(pady=5)

task_list = tk.Listbox(window, width=45, height=12, font=("Arial", 11))
task_list.pack(pady=10)

delete_button = tk.Button(window, text="Delete Selected Task",
                          width=18, command=delete_task)
delete_button.pack(pady=5)

# Start the Tkinter event loop so the window responds to user actions.
window.mainloop()
