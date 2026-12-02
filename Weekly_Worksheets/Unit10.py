# Unit 10 Consolidate - Task 1
# Team-style software project: GUI Task Manager with JSON data persistence.
# Uses Python's built-in tkinter and json libraries.

import json
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

DATA_FILE = Path(__file__).parent / "unit10_tasks.json"
tasks = []


def load_tasks():
    """Load saved tasks from JSON when the application starts."""
    global tasks

    if not DATA_FILE.exists():
        tasks = []
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded_data = json.load(file)

        if isinstance(loaded_data, list):
            tasks = loaded_data
        else:
            tasks = []
            messagebox.showwarning("Data warning", "Task data format was not valid.")
    except (json.JSONDecodeError, OSError):
        tasks = []
        messagebox.showwarning("Data warning", "Could not read saved tasks.")


def save_tasks():
    """Save the current task list to a JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError:
        messagebox.showerror("Save error", "Tasks could not be saved.")


def refresh_list():
    """Refresh the visible task list."""
    task_list.delete(0, tk.END)

    for task in tasks:
        task_list.insert(
            tk.END,
            f"{task['title']}  |  {task['status']}  |  {task['priority']}"
        )


def add_task():
    """Validate and add a task."""
    title = title_entry.get().strip()
    description = description_entry.get().strip()
    priority = priority_var.get()

    if not title:
        messagebox.showwarning("Missing title", "Please enter a task title.")
        return

    tasks.append({
        "title": title,
        "description": description,
        "status": "To Do",
        "priority": priority
    })

    save_tasks()
    refresh_list()
    title_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)
    messagebox.showinfo("Task added", "Task added successfully.")


def selected_task_index():
    """Return the selected task index, or None if nothing is selected."""
    selection = task_list.curselection()
    if not selection:
        messagebox.showinfo("Select task", "Please select a task first.")
        return None
    return selection[0]


def mark_completed():
    """Change the selected task status to Completed."""
    index = selected_task_index()
    if index is None:
        return

    tasks[index]["status"] = "Completed"
    save_tasks()
    refresh_list()


def delete_task():
    """Delete the selected task after confirmation."""
    index = selected_task_index()
    if index is None:
        return

    if messagebox.askyesno("Confirm deletion", "Delete the selected task?"):
        tasks.pop(index)
        save_tasks()
        refresh_list()


def search_tasks():
    """Filter the displayed list using the search text."""
    query = search_entry.get().strip().lower()
    task_list.delete(0, tk.END)

    for task in tasks:
        if query in task["title"].lower():
            task_list.insert(
                tk.END,
                f"{task['title']}  |  {task['status']}  |  {task['priority']}"
            )


# Build the graphical user interface.
root = tk.Tk()
root.title("Unit 10 - Task Management System")
root.geometry("620x570")

tk.Label(root, text="Task Management System",
         font=("Arial", 18, "bold")).pack(pady=12)

form = tk.Frame(root)
form.pack(pady=5)

tk.Label(form, text="Task title:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
title_entry = tk.Entry(form, width=42)
title_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form, text="Description:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
description_entry = tk.Entry(form, width=42)
description_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form, text="Priority:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
priority_var = tk.StringVar(value="Medium")
priority_menu = tk.OptionMenu(form, priority_var, "High", "Medium", "Low")
priority_menu.grid(row=2, column=1, sticky="w", padx=5, pady=5)

tk.Button(root, text="Add Task", width=18, command=add_task).pack(pady=5)

search_frame = tk.Frame(root)
search_frame.pack(pady=5)
tk.Label(search_frame, text="Search title:").pack(side=tk.LEFT, padx=5)
search_entry = tk.Entry(search_frame, width=28)
search_entry.pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="Search", command=search_tasks).pack(side=tk.LEFT)

task_list = tk.Listbox(root, width=75, height=14)
task_list.pack(pady=12)

buttons = tk.Frame(root)
buttons.pack(pady=5)
tk.Button(buttons, text="Mark Completed", command=mark_completed).pack(side=tk.LEFT, padx=5)
tk.Button(buttons, text="Delete Selected", command=delete_task).pack(side=tk.LEFT, padx=5)
tk.Button(buttons, text="Show All", command=refresh_list).pack(side=tk.LEFT, padx=5)

# Load saved data before displaying the main window.
load_tasks()
refresh_list()

# Start the GUI event loop.
root.mainloop()
