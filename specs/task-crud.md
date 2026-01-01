# Spec: Task CRUD Operations (v3)

This document outlines the specifications for the core Create, Read, Update, and Delete (CRUD) functionality of the Todo application.

## 1. Application Flow and Menu

The application will operate in a continuous loop. Before displaying the menu or a list of tasks, the console screen should be cleared to ensure a clean presentation. After an action is completed, the menu will be displayed again.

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
    "id": int,          # Unique, never-reused integer
    "title": str,       # Task title (mandatory)
    "description": str, # Optional description
    "completed": bool   # False by default
}
```
### In-Memory Storage
- All task objects will be stored in a single list: `tasks = []`
- A counter will manage the next available ID: `next_task_id = 1`. This counter only ever increments to prevent ID reuse.

## 3. Display Standards

- **Screen Clearing:** The console screen must be cleared before the main menu is displayed and before the task list is displayed.
- **Color Coding (Optional but Recommended):**
  - **Success:** Messages should be green (e.g., `Success: Task added.`).
  - **Error:** Messages should be red (e.g., `Error: Task not found.`).
  - **Info/Prompts:** Messages should be yellow or default terminal color (e.g., `Enter task ID:`).
  - **Headers:** Menu and task list headers should be a distinct color like blue or cyan.

## 4. User Stories

- **US1 (Add Task):** As a user, I want to add a new task.
- **US2 (View Tasks):** As a user, I want to view all my tasks.
- **US3 (Update Task):** As a user, I want to update an existing task.
- **US4 (Delete Task):** As a user, I want to safely delete a task.
- **US5 (Toggle Status):** As a user, I want to mark a task's status.
- **US6 (Exit):** As a user, I want to exit the application.

## 5. Acceptance Criteria

### AC1: Add Task
- **Given:** User chooses option `1`.
- **When:** The system prompts for a title and (optionally) a description.
- **Then:** A new task is created using the `next_task_id`, and `next_task_id` is incremented.
- **And:** The task's `completed` status is `False`.
- **And:** A success message is shown: `Success: Task <ID> added.`

### AC2: View Tasks
- **Given:** User chooses option `2`.
- **When:** The task list is not empty.
- **Then:** The screen is cleared.
- **And:** A header is displayed, e.g., `--- Your Tasks ---`.
- **And:** Tasks are listed with format `[ID] [Status] Title`. A non-empty description is appended as ` - Description`.
- **Scenario:** The task list is empty.
- **Then:** Display message: `No tasks to show.`

### AC3: Update Task
- **Given:** User chooses option `3`.
- **When:** The user enters a valid task ID.
- **Then:** The system prompts for a new title with the current value visible.
  - **Example:** `Enter new title (current: 'Buy milk', press Enter to keep):`
- **And:** The system prompts for a new description similarly.
  - **Example:** `Enter new description (current: '2% milk', press Enter to keep):`
- **And:** If the user enters new text, the value is updated. If they press Enter without text, the value is unchanged.
- **And:** A confirmation message is shown: `Success: Task <ID> updated.`

### AC4: Mark Task Status
- **Given:** User chooses option `4`.
- **When:** The user enters a valid task ID.
- **Then:** The task's `completed` status is toggled.
- **And:** A confirmation message indicates the new status: `Success: Task <ID> marked as complete.` or `Success: Task <ID> marked as incomplete.`.

### AC5: Delete Task
- **Given:** User chooses option `5`.
- **When:** The user enters a valid task ID.
- **Then:** The system asks for confirmation.
  - **Example:** `Delete task 'Buy milk'? (y/n):`
- **And:** If the user confirms ('y' or 'Y'), the task is permanently removed.
- **And:** A success message is shown: `Success: Task <ID> deleted.`
- **And:** If the user denies ('n' or 'N'), the action is cancelled: `Info: Delete operation cancelled.`

### AC6: Exit
- **Given:** User chooses option `6`.
- **Then:** The application terminates with a message: `Goodbye!`.

## 6. Edge Cases & Error Handling

- **E1 (Invalid ID):** For any action requiring an ID, if the ID is not found, show error: `Error: Task with ID <ID> not found.`
- **E2 (Non-numeric ID):** If input for an ID is not a valid integer, show error: `Error: Please enter a valid number for the task ID.`
- **E3 (Empty Title on Add):** If title is empty during task creation, show error: `Error: Title cannot be empty.`
- **E4 (Empty update):** If a user provides no new text for title or description during an update, show message: `Info: No changes made to task <ID>.`
- **E5 (Invalid Menu Choice):** If menu input is invalid, show error: `Error: Invalid choice. Please select a number from the menu.`
- **E6 (Invalid Delete Confirmation):** If user input for delete confirmation is not 'y' or 'n' (case-insensitive), repeat the confirmation prompt.