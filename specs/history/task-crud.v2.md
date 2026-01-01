# Spec: Task CRUD Operations (v2)

This document outlines the specifications for the core Create, Read, Update, and Delete (CRUD) functionality of the Todo application.

## 1. Application Flow and Menu

The application will operate in a continuous loop. After starting, it will display a menu of options. After an action is completed, the menu will be displayed again.

### Main Menu
The user will be presented with the following options:
```
--- Todo Menu ---
1. Add Task
2. View All Tasks
3. Update Task
4. Mark Task Complete/Incomplete
5. Delete Task
6. Exit
```

## 2. Data Structures

### Task Object
Each task will be stored as a dictionary with the following structure:
```python
{
    "id": int,          # Unique, auto-incrementing integer
    "title": str,       # Task title (mandatory)
    "description": str, # Optional description (can be an empty string)
    "completed": bool   # False by default
}
```
### In-Memory Storage
All task objects will be stored in a single list in memory.
`tasks = []`

## 3. User Stories

- **US1 (Add Task):** As a user, I want to add a new task with a title and an optional description, so I can capture what I need to do.
- **US2 (View Tasks):** As a user, I want to view a list of all my tasks, including their ID, status, and content, so I can see everything I have to do.
- **US3 (Update Task):** As a user, I want to update the title or description of an existing task, so I can modify or correct it.
- **US4 (Delete Task):** As a user, I want to delete a task by its ID, so I can remove items that are no longer needed.
- **US5 (Toggle Status):** As a user, I want to mark a task as "complete" or "incomplete", so I can track my progress.
- **US6 (Exit):** As a user, I want to exit the application when I am finished.

## 4. Acceptance Criteria

### AC1: Add Task
- **Scenario:** A user wants to add a new task.
- **Given:** The user chooses option `1` from the main menu.
- **When:** The system prompts for a title.
- **And:** The user provides a non-empty title.
- **And:** The system prompts for an optional description.
- **Then:** The system creates a new task (as per the data structure) with a unique, auto-incrementing integer ID (starting from 1).
- **And:** The new task's `completed` status is set to `False`.
- **And:** The system displays a confirmation message: `Success: Task <ID> added.`

### AC2: View Tasks
- **Scenario:** A user wants to see all tasks.
- **Given:** The user chooses option `2`.
- **When:** The list of tasks is not empty.
- **Then:** The system displays a header, e.g., `--- Your Tasks ---`.
- **And:** Each task is displayed on a new line.
- **And:** The status is `[ ]` for incomplete (`completed: False`) and `[X]` for complete (`completed: True`).
- **And:** The format is `[ID] [Status] Title`. If a description exists, it is appended as ` - Description`.
- **Example (with description):** `[1] [ ] Buy milk - Need to get 2% milk.`
- **Example (without description):** `[2] [X] Finish report`
- **Scenario:** A user wants to see all tasks when none exist.
- **Given:** The user chooses option `2`.
- **When:** The list of tasks is empty.
- **Then:** The system displays the message: `No tasks to show.`

### AC3: Update Task
- **Scenario:** A user wants to update an existing task.
- **Given:** The user chooses option `3`.
- **When:** The system prompts for the task ID.
- **And:** The user enters a valid, existing task ID.
- **And:** The system prompts for a new title, showing the current one.
- **And:** The system prompts for a new description, showing the current one.
- **Then:** If the user provides new text for the title, the task's title is updated. If they enter an empty string, the title remains unchanged.
- **And:** If the user provides new text for the description, the task's description is updated. If they enter an empty string, the description remains unchanged.
- **And:** The system displays a confirmation message: `Success: Task <ID> updated.`

### AC4: Mark Task Status
- **Scenario:** A user wants to change the completion status of a task.
- **Given:** The user chooses option `4`.
- **When:** The system prompts for the task ID.
- **And:** The user enters a valid, existing task ID.
- **Then:** The task's `completed` status is toggled (`False` -> `True`, `True` -> `False`).
- **And:** The system displays a confirmation message, e.g., `Success: Task <ID> marked as complete.` or `Success: Task <ID> marked as incomplete.`.

### AC5: Delete Task
- **Scenario:** A user wants to delete a task.
- **Given:** The user chooses option `5`.
- **When:** The system prompts for the task ID.
- **And:** The user enters a valid, existing task ID.
- **Then:** The task is permanently removed from the in-memory list.
- **And:** The system displays a confirmation message: `Success: Task <ID> deleted.`

### AC6: Exit
- **Scenario:** A user wants to exit.
- **Given:** The user chooses option `6`.
- **Then:** The application loop terminates and a goodbye message is shown, e.g., `Goodbye!`.

## 5. Edge Cases & Error Handling

- **E1 (Invalid ID):** If a user provides a non-existent task ID for any action, show error: `Error: Task with ID <ID> not found.`
- **E2 (Non-numeric ID):** If a user provides a non-numeric value for an ID, show error: `Error: Please enter a valid number for the task ID.`
- **E3 (Empty Title on Add):** If a user tries to add a task with an empty title, show error: `Error: Title cannot be empty.`
- **E4 (Empty update):** If a user tries to update a task but provides no new text for either title or description, show message: `Info: No changes made to task <ID>.`
- **E5 (Invalid Menu Choice):** If a user enters a number not in the menu range (1-6) or non-numeric input, show error: `Error: Invalid choice. Please select a number from the menu.`
