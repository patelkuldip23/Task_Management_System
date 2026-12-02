
import json
from pathlib import Path
from datetime import datetime


# Store JSON data inside the project folder
DATA_FILE = Path(__file__).parent / "tasks.json"

VALID_PRIORITIES = ["High", "Medium", "Low"]
VALID_STATUSES = ["To Do", "In Progress", "Completed"]


# -------------------------------
# DATA STORAGE FUNCTIONS
# -------------------------------

def load_tasks():
    """Load saved tasks from JSON file."""

    try:
        if not DATA_FILE.exists():
            return []

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            print("Error: Invalid task data format.")
            return []

        return tasks

    except json.JSONDecodeError:
        print("Error: JSON file contains invalid data.")
        return []

    except OSError:
        print("Error: Unable to read task storage.")
        return []


def save_tasks(tasks):
    """Save tasks permanently in JSON format."""

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        return True

    except OSError:
        print("Error: Unable to save task data.")
        return False


# -------------------------------
# VALIDATION FUNCTIONS
# -------------------------------

def get_valid_date():
    """Get a valid date from the user."""

    while True:
        due_date = input("Enter Due Date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(due_date, "%d-%m-%Y")
            return due_date

        except ValueError:
            print("Invalid date! Please use DD-MM-YYYY.")


def get_valid_priority():
    """Get a valid task priority."""

    while True:
        priority = input("Enter Priority (High/Medium/Low): ")
        priority = priority.strip().title()

        if priority in VALID_PRIORITIES:
            return priority

        print("Invalid priority! Choose High, Medium or Low.")


def find_task(tasks, task_id):
    """Find a task using its unique ID."""

    for task in tasks:
        if task["id"].lower() == task_id.lower():
            return task

    return None


# -------------------------------
# 1. ADD NEW TASK
# -------------------------------

def add_task():

    tasks = load_tasks()

    print("\n========== ADD NEW TASK ==========")

    task_id = input("Enter Task ID: ").strip()

    if not task_id:
        print("Error: Task ID cannot be empty.")
        return

    if find_task(tasks, task_id):
        print("Error: This Task ID already exists.")
        return

    title = input("Enter Task Title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = input("Enter Description: ").strip()

    priority = get_valid_priority()

    due_date = get_valid_date()

    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "status": "To Do",
        "priority": priority,
        "due_date": due_date
    }

    tasks.append(task)

    if save_tasks(tasks):
        print("\nTask added successfully!")


# -------------------------------
# 2. VIEW ALL TASKS
# -------------------------------

def view_tasks():

    tasks = load_tasks()

    print("\n========== ALL TASKS ==========")

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:

        print("\n" + "-" * 40)

        print(f"Task ID     : {task['id']}")
        print(f"Title       : {task['title']}")
        print(f"Description : {task['description']}")
        print(f"Status      : {task['status']}")
        print(f"Priority    : {task['priority']}")
        print(f"Due Date    : {task['due_date']}")

    print("\n" + "-" * 40)
    print(f"Total Tasks: {len(tasks)}")


# -------------------------------
# 3. UPDATE TASK
# -------------------------------

def update_task():

    tasks = load_tasks()

    print("\n========== UPDATE TASK ==========")

    task_id = input("Enter Task ID to update: ").strip()

    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    print("\nLeave a field blank to keep its current value.")

    new_title = input(
        f"New Title [{task['title']}]: "
    ).strip()

    new_description = input(
        f"New Description [{task['description']}]: "
    ).strip()

    if new_title:
        task["title"] = new_title

    if new_description:
        task["description"] = new_description

    print("\nSelect New Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")
    print("Press Enter to keep current priority.")

    priority_choice = input("Enter choice: ").strip()

    priority_options = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    if priority_choice in priority_options:
        task["priority"] = priority_options[priority_choice]

    elif priority_choice:
        print("Invalid priority choice.")
        return

    new_date = input(
        f"New Due Date [{task['due_date']}] (DD-MM-YYYY): "
    ).strip()

    if new_date:
        try:
            datetime.strptime(new_date, "%d-%m-%Y")
            task["due_date"] = new_date

        except ValueError:
            print("Invalid date. Update cancelled.")
            return

    if save_tasks(tasks):
        print("\nTask updated successfully!")


# -------------------------------
# 4. MARK TASK AS COMPLETED
# -------------------------------

def complete_task():

    tasks = load_tasks()

    print("\n========== COMPLETE TASK ==========")

    task_id = input("Enter Task ID: ").strip()

    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    print(f"Current Status: {task['status']}")

    print("\nSelect New Status:")
    print("1. To Do")
    print("2. In Progress")
    print("3. Completed")

    choice = input("Enter choice: ").strip()

    status_options = {
        "1": "To Do",
        "2": "In Progress",
        "3": "Completed"
    }

    if choice not in status_options:
        print("Invalid status choice.")
        return

    task["status"] = status_options[choice]

    if save_tasks(tasks):
        print("\nTask status updated successfully!")
        print(f"New Status: {task['status']}")


# -------------------------------
# 5. DELETE TASK
# -------------------------------

def delete_task():

    tasks = load_tasks()

    print("\n========== DELETE TASK ==========")

    task_id = input("Enter Task ID to delete: ").strip()

    task = find_task(tasks, task_id)

    if not task:
        print("Error: Task not found.")
        return

    print(f"Task: {task['title']}")

    confirmation = input(
        "Are you sure you want to delete this task? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        tasks.remove(task)

        if save_tasks(tasks):
            print("Task deleted successfully!")

    elif confirmation == "no":
        print("Deletion cancelled.")

    else:
        print("Invalid confirmation. Deletion cancelled.")


# -------------------------------
# 6. SEARCH TASKS
# -------------------------------

def search_tasks():

    tasks = load_tasks()

    print("\n========== SEARCH TASKS ==========")

    if not tasks:
        print("No tasks available.")
        return

    keyword = input("Enter Task ID or Title: ").strip().lower()

    if not keyword:
        print("Search value cannot be empty.")
        return

    results = [
        task for task in tasks
        if keyword in task["id"].lower()
        or keyword in task["title"].lower()
    ]

    if not results:
        print("No matching tasks found.")
        return

    for task in results:

        print("\n" + "-" * 35)
        print(f"ID       : {task['id']}")
        print(f"Title    : {task['title']}")
        print(f"Status   : {task['status']}")
        print(f"Priority : {task['priority']}")
        print(f"Due Date : {task['due_date']}")

    print(f"\nMatching Tasks: {len(results)}")


# -------------------------------
# 7. FILTER TASKS
# -------------------------------

def filter_tasks():

    tasks = load_tasks()

    print("\n========== FILTER TASKS ==========")

    if not tasks:
        print("No tasks available.")
        return

    print("1. Filter by Status")
    print("2. Filter by Priority")

    choice = input("Enter choice: ").strip()

    if choice == "1":

        print("\nAvailable Statuses:")
        for status in VALID_STATUSES:
            print("-", status)

        value = input("Enter Status: ").strip().title()

        if value not in VALID_STATUSES:
            print("Invalid status.")
            return

        results = [
            task for task in tasks
            if task["status"] == value
        ]

    elif choice == "2":

        print("\nAvailable Priorities:")
        for priority in VALID_PRIORITIES:
            print("-", priority)

        value = input("Enter Priority: ").strip().title()

        if value not in VALID_PRIORITIES:
            print("Invalid priority.")
            return

        results = [
            task for task in tasks
            if task["priority"] == value
        ]

    else:
        print("Invalid choice.")
        return

    if not results:
        print("No matching tasks found.")
        return

    for task in results:

        print("\n" + "-" * 35)
        print(f"ID       : {task['id']}")
        print(f"Title    : {task['title']}")
        print(f"Status   : {task['status']}")
        print(f"Priority : {task['priority']}")
        print(f"Due Date : {task['due_date']}")

    print(f"\nMatching Tasks: {len(results)}")


# -------------------------------
# MAIN MENU
# -------------------------------

def display_menu():

    print("\n" + "=" * 45)
    print("          TASK MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Manage Task Status")
    print("5. Delete Task")
    print("6. Search Tasks")
    print("7. Filter Tasks")
    print("8. Exit")

    print("=" * 45)


def main():

    print("\nWelcome to Task Management System!")

    while True:

        display_menu()

        choice = input("Enter your choice (1-8): ").strip()

        try:

            if choice == "1":
                add_task()

            elif choice == "2":
                view_tasks()

            elif choice == "3":
                update_task()

            elif choice == "4":
                complete_task()

            elif choice == "5":
                delete_task()

            elif choice == "6":
                search_tasks()

            elif choice == "7":
                filter_tasks()

            elif choice == "8":
                print("\nThank you for using Task Management System!")
                print("Goodbye!")
                break

            else:
                print("Invalid choice! Enter a number from 1 to 8.")

        except (OSError, KeyError, TypeError) as error:
            print(f"An unexpected data error occurred: {error}")

        except KeyboardInterrupt:
            print("\nApplication interrupted by user.")
            break


# Start the application

if __name__ == "__main__":
    main()
