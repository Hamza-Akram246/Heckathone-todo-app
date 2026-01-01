# src/main.py
# Implements the Todo CLI application as specified in specs/task-crud.md (v3)

import os
import sys

# --- Spec Section 2: Data Structures ---
tasks = []
next_task_id = 1

# --- Spec Section 3: Display Standards (Color Coding) ---
class Colors:
    """ANSI color codes for console output."""
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'

def print_color(text, color):
    """Prints text in a given color."""
    print(f"{color}{text}{Colors.RESET}")

# --- Spec Section 3: Display Standards (Screen Clearing) ---
def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

# --- Helper Functions ---
def get_task_by_id(task_id):
    """Finds a task in the global list by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def get_id_from_user():
    """Prompts user for a task ID and handles validation (E2)."""
    try:
        task_id_str = input("Enter the task ID: ")
        return int(task_id_str)
    except ValueError:
        print_color("Error: Please enter a valid number for the task ID.", Colors.RED)
        return None

# --- Spec Section 5: Acceptance Criteria ---

def display_menu():
    """Displays the main menu of the application."""
    clear_screen()
    print_color("--- Todo Menu ---", Colors.BLUE)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete/Incomplete")
    print("5. Delete Task")
    print("6. Exit")
    print("-" * 17)

def add_task():
    """AC1: Adds a new task."""
    global next_task_id
    print_color("\n--- Add New Task ---", Colors.CYAN)
    
    title = input("Enter task title: ").strip()
    if not title:
        # E3 (Empty Title on Add)
        print_color("Error: Title cannot be empty.", Colors.RED)
        return

    description = input("Enter task description (optional): ").strip()
    
    new_task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "completed": False
    }
    tasks.append(new_task)
    print_color(f"Success: Task {next_task_id} added.", Colors.GREEN)
    next_task_id += 1

def view_tasks():
    """AC2: Displays all tasks."""
    clear_screen()
    print_color("--- Your Tasks ---", Colors.BLUE)
    
    if not tasks:
        print("No tasks to show.")
        return
        
    for task in tasks:
        status = "[X]" if task["completed"] else "[ ]"
        desc_part = f" - {task['description']}" if task["description"] else ""
        print(f"[{task['id']}] {status} {task['title']}{desc_part}")

def update_task():
    """AC3: Updates an existing task."""
    task_id = get_id_from_user()
    if task_id is None:
        return

    task = get_task_by_id(task_id)

    if task is None:
        # E1 (Invalid ID)
        print_color(f"Error: Task with ID {task_id} not found.", Colors.RED)
        return

    print_color("\n--- Update Task ---", Colors.CYAN)
    
    print(f"Enter new title (current: '{task['title']}', press Enter to keep):")
    new_title = input().strip()
    
    print(f"Enter new description (current: '{task['description']}', press Enter to keep):")
    new_description = input().strip()

    # E4 (Empty update)
    if not new_title and not new_description:
        # This check is slightly different from spec for better UX.
        # The spec says "provides no new text". An empty string IS new text if the old one wasn't empty.
        # But for this simple app, we'll treat providing an empty string for both as "no change".
        print_color(f"Info: No changes made to task {task_id}.", Colors.YELLOW)
        return
    
    changed = False
    if new_title:
        task["title"] = new_title
        changed = True
    
    # Allow clearing the description
    if new_description or (not new_description and task['description']):
        task['description'] = new_description
        changed = True

    if changed:
        print_color(f"Success: Task {task_id} updated.", Colors.GREEN)
    else:
        # Re-issue info message if only whitespace was entered, etc.
        print_color(f"Info: No changes made to task {task_id}.", Colors.YELLOW)


def mark_task_status():
    """AC4: Toggles the completion status of a task."""
    task_id = get_id_from_user()
    if task_id is None:
        return

    task = get_task_by_id(task_id)

    if task is None:
        # E1 (Invalid ID)
        print_color(f"Error: Task with ID {task_id} not found.", Colors.RED)
        return
        
    task["completed"] = not task["completed"]
    
    status_text = "complete" if task["completed"] else "incomplete"
    print_color(f"Success: Task {task_id} marked as {status_text}.", Colors.GREEN)

def delete_task():
    """AC5: Deletes a task after confirmation."""
    task_id = get_id_from_user()
    if task_id is None:
        return

    task = get_task_by_id(task_id)

    if task is None:
        # E1 (Invalid ID)
        print_color(f"Error: Task with ID {task_id} not found.", Colors.RED)
        return
    
    while True:
        confirm = input(f"Delete task '{task['title']}'? (y/n): ").strip().lower()
        if confirm in ['y', 'yes']:
            tasks.remove(task)
            print_color(f"Success: Task {task_id} deleted.", Colors.GREEN)
            return
        elif confirm in ['n', 'no']:
            print_color("Info: Delete operation cancelled.", Colors.YELLOW)
            return
        else:
            # E6 (Invalid Delete Confirmation)
            print_color("Invalid input. Please enter 'y' or 'n'.", Colors.YELLOW)

def main():
    """Main application loop (Spec Section 1)."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            mark_task_status()
        elif choice == '5':
            delete_task()
        elif choice == '6':
            # AC6: Exit
            print_color("Goodbye!", Colors.BLUE)
            sys.exit(0)
        else:
            # E5 (Invalid Menu Choice)
            print_color("Error: Invalid choice. Please select a number from the menu.", Colors.RED)
        
        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()