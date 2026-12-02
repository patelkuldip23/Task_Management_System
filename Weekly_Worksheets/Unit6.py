# Unit 6 Consolidate - Task 1
# Modular To-Do List Manager using separate functions.

tasks = []


def add_task():
    """Add a new task to the list."""
    title = input("Enter task: ").strip()
    if title:
        tasks.append({"title": title, "completed": False})
        print("Task added successfully.")
    else:
        print("Task title cannot be empty.")


def display_tasks():
    """Display all tasks and their completion status."""
    if not tasks:
        print("No tasks have been added.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Not completed"
        print(f"{number}. {task['title']} - {status}")


def complete_task():
    """Mark a task as completed using its list number."""
    display_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed.")
        else:
            print("Task number does not exist.")
    except ValueError:
        print("Please enter a valid whole number.")


def main():
    """Display the menu and call the required functions."""
    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add task")
        print("2. Display tasks")
        print("3. Mark task completed")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select 1 to 4.")


if __name__ == "__main__":
    main()
