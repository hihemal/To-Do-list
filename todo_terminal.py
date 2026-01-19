import json
import os
from datetime import datetime

# Define the filename for storing tasks
TASKS_FILE = "tasks.json"

def load_tasks():
    """
    Loads tasks from the JSON file.
    If the file doesn't exist, returns an empty list.
    """
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """
    Saves the list of tasks to the JSON file.
    """
    try:
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)
        print("Tasks saved successfully!")
    except IOError:
        print("Error: Could not save tasks.")

def add_task(tasks):
    """
    Asks the user for a task description and due date.
    """
    title = input("Enter task description: ").strip()
    if title:
        due_date = input("Enter due date (YYYY-MM-DD HH:MM) or press Enter to skip: ").strip()
        # Store due_date in the dictionary
        task = {"title": title, "completed": False, "due_date": due_date}
        tasks.append(task)
        save_tasks(tasks)
        print(f"Task '{title}' added.")
    else:
        print("Task description cannot be empty.")

def view_tasks(tasks):
    """
    Displays all tasks with their index, status, and due date.
    """
    if not tasks:
        print("\nYour To-Do List is empty.")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "[x]" if task["completed"] else "[ ]"
        title = task['title']
        due_date = task.get('due_date', '')
        
        display_str = f"{index}. {status} {title}"
        if due_date:
            display_str += f" (Due: {due_date})"
            
            # Check for expiration
            try:
                due_dt = datetime.strptime(due_date, "%Y-%m-%d %H:%M")
                if datetime.now() > due_dt and not task["completed"]:
                    display_str += " [EXPIRED]"
            except ValueError:
                pass # Ignore invalid date formats if user typed it wrong

        print(display_str)
    print("------------------")

def complete_task(tasks):
    """
    Marks a selected task as completed.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter the number of the task to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    """
    Deletes a selected task from the list.
    """
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{removed['title']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    """
    Main function to run the application loop.
    """
    tasks = load_tasks()

    while True:
        print("\n=== HR Hemal’s To-Do List (Terminal) ===")
        print("1. Add a Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete a Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye! Your tasks are saved.")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
