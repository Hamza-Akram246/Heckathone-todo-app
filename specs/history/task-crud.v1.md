# Spec: Task CRUD Operations

This document outlines the specifications for the core Create, Read, Update, and Delete (CRUD) functionality of the Todo application.

## 1. User Stories

- **US1 (Add Task):** As a user, I want to add a new task with a title and an optional description, so I can capture what I need to do.
- **US2 (View Tasks):** As a user, I want to view a list of all my tasks, including their ID, status, and content, so I can see everything I have to do.
- **US3 (Update Task):** As a user, I want to update the title or description of an existing task, so I can modify or correct it.
- **US4 (Delete Task):** As a user, I want to delete a task by its ID, so I can remove items that are no longer needed.
- **US5 (Toggle Status):** As a user, I want to mark a task as "complete" or "incomplete", so I can track my progress.

## 2. Acceptance Criteria

### AC1: Add Task
- **Scenario:** A user wants to add a new task.
- **Given:** The user chooses the "Add Task" option from the main menu.
- **When:** The system prompts the user for a title.
- **And:** The user provides a non-empty title.
- **And:** The system prompts the user for an optional description.
- **Then:** The system creates a new task with a unique, auto-incrementing integer ID (starting from 1).
- **And:** The new task's status is set to "incomplete" by default.
- **And:** The system displays a confirmation message: `Success: Task <ID> added.`

### AC2: View Tasks
- **Scenario:** A user wants to see all tasks.
- **Given:** The user chooses the "View All Tasks" option.
- **When:** The list of tasks is not empty.
- **Then:** The system displays a header, e.g., `--- Your Tasks ---`.
- **And:** Each task is displayed on a new line in the format: `[ID] [Status] Title - Description`.
- **And:** The status is represented as `[ ]` for incomplete and `[X]` for complete.
- **Example:**
  ```
  --- Your Tasks ---
  [1] [ ] Buy milk - Need to get 2% milk.
  [2] [X] Finish report
  ```
- **Scenario:** A user wants to see all tasks when none exist.
- **Given:** The user chooses the "View All Tasks" option.
- **When:** The list of tasks is empty.
- **Then:** The system displays the message: `No tasks to show.`

### AC3: Update Task
- **Scenario:** A user wants to update an existing task.
- **Given:** The user chooses the "Update Task" option.
- **When:** The system prompts for the task ID.
-
- **And:** The user enters a valid, existing task ID.
- **And:** The system prompts for a new title.
- **And:** The system prompts for a new description.
- **Then:** The task corresponding to the ID is updated.
- **And:** If the new title is not empty, the task's title is updated.
- **And:** If the new description is not empty, the task's description is updated.
- **And:** If a field is left blank, the original value is kept.
- **And:** The system displays a confirmation message: `Success: Task <ID> updated.`

### AC4: Delete Task
- **Scenario:** A user wants to delete a task.
- **Given:** The user chooses the "Delete Task" option.
- **When:** The system prompts for the task ID.
- **And:** The user enters a valid, existing task ID.
- **Then:** The task is permanently removed from the in-memory list.
- **And:** The system displays a confirmation message: `Success: Task <ID> deleted.`

### AC5: Mark Task Status
- **Scenario:** A user wants to change the completion status of a task.
- **Given:** The user chooses the "Mark Task Complete/Incomplete" option.
- **When:** The system prompts for the task ID.
- **And:** The user enters a valid, existing task ID.
- **Then:** The task's status is toggled (incomplete becomes complete, complete becomes incomplete).
- **And:** The system displays a confirmation message, e.g., `Success: Task <ID> marked as complete.` or `Success: Task <ID> marked as incomplete.`.

## 3. Edge Cases & Error Handling

- **E1 (Invalid ID):** If a user provides a non-existent task ID for updating, deleting, or marking status, the system will show an error: `Error: Task with ID <ID> not found.`
- **E2 (Non-numeric ID):** If a user provides a non-numeric value when an ID is expected, the system will show an error: `Error: Please enter a valid number for the task ID.`
- **E3 (Empty Title on Add):** If a user tries to add a task with an empty title, the system will show an error: `Error: Title cannot be empty.` and the task will not be created.
- **E4 (Empty update):** If a user tries to update a task but provides no new information for either title or description, the system does nothing and shows a message: `Info: No changes made to task <ID>.`
