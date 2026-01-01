# Phase 1: In-Memory Python Todo App

This is a simple, command-line (CLI) Todo application built in Python. All data is stored in-memory, meaning all tasks will be lost when the application is closed.

This project was developed following a strict Spec-Driven Development (SDD) process.

## Features

- **Add Task:** Add a new task with a title and an optional description.
- **View All Tasks:** See a list of all current tasks, including their ID, completion status, title, and description.
- **Update Task:** Modify the title and/or description of an existing task.
- **Mark as Complete/Incomplete:** Toggle the completion status of a task.
- **Delete Task:** Remove a task from the list.

## Requirements

- Python 3.13+

## How to Run

1.  **Navigate to the project directory:**
    ```sh
    cd todo-phase1
    ```

2.  **Run the application:**
    ```sh
    python src/main.py
    ```

## Usage

Once the application is running, a menu will be displayed with the following options:

```
--- Todo Menu ---
1. Add Task
2. View All Tasks
3. Update Task
4. Mark Task Complete/Incomplete
5. Delete Task
6. Exit
```

Simply enter the number corresponding to the action you wish to perform and follow the on-screen prompts.
