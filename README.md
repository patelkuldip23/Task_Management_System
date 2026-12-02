
# Task Management System

## 1. Project Description

The Task Management System is a Python-based command-line application that helps users organise and manage their daily tasks.

Users can create, view, update, complete, search, filter and delete tasks.

## 2. Project Objectives

- Provide an easy-to-use task management system.
- Allow users to organise tasks by priority and status.
- Store task information permanently using JSON.
- Handle invalid inputs and unexpected errors.

## 3. Technologies Used

- Python
- Visual Studio Code
- JSON for data storage
- Python Standard Libraries:
  - json
  - pathlib
  - datetime

## 4. Main Features

1. Add New Task
2. View All Tasks
3. Update Task
4. Manage Task Status
5. Delete Task
6. Search Tasks
7. Filter Tasks
8. Exit Application

## 5. Task Information

Each task contains:

- Unique Task ID
- Task Title
- Description
- Status
- Priority
- Due Date

## 6. Data Storage

The application uses a JSON file named tasks.json.

Task information is saved in this file and remains available after the application is closed and restarted.

## 7. Installation and Setup

1. Install Python 3.
2. Download or copy the project files.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

python main.py

## 8. How to Use

Run the application using Python.

Select an option from the main menu by entering a number between 1 and 8.

Follow the instructions displayed on the terminal to manage tasks.

## 9. Error Handling

The application includes:

- Empty task ID validation
- Empty title validation
- Duplicate task ID prevention
- Priority validation
- Due date validation
- Task not found messages
- Invalid menu selection handling
- JSON file error handling

## 10. Testing

The application has been tested for:

- Adding tasks
- Viewing saved tasks
- Updating task details
- Changing task status
- Deleting tasks
- Searching tasks
- Filtering tasks
- Saving data after restarting the application

## 11. Project Files

- main.py: Main application source code
- tasks.json: Persistent task storage
- README.md: Project documentation
