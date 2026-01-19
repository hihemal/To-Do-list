import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

# Define the filename for storing tasks (same as terminal version)
TASKS_FILE = "tasks.json"

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HR Hemal’s To-Do List")
        self.root.geometry("400x500") # Increased height for extra input

        # Define colors and fonts
        self.bg_color = "#f0f0f0"
        self.root.configure(bg=self.bg_color)
        self.font_style = ("Arial", 12)

        # Initialize tasks list
        self.tasks = self.load_tasks()

        # UI Components
        self.create_widgets()
        
        # Populate listbox
        self.update_listbox()

    def create_widgets(self):
        # Input Frame
        input_frame = tk.Frame(self.root, bg=self.bg_color)
        input_frame.pack(pady=10)

        # Task Entry Label and Box
        tk.Label(input_frame, text="Task:", bg=self.bg_color, font=self.font_style).grid(row=0, column=0, padx=5, sticky="e")
        self.task_entry = tk.Entry(input_frame, font=self.font_style, width=25)
        self.task_entry.grid(row=0, column=1, padx=5, pady=5)
        self.task_entry.bind('<Return>', lambda event: self.add_task())

        # Due Date Label and Box
        tk.Label(input_frame, text="Due (YYYY-MM-DD HH:MM):", bg=self.bg_color, font=("Arial", 10)).grid(row=1, column=0, padx=5, sticky="e")
        self.due_entry = tk.Entry(input_frame, font=("Arial", 10), width=25)
        self.due_entry.grid(row=1, column=1, padx=5, pady=5)
        self.due_entry.bind('<Return>', lambda event: self.add_task())

        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg=self.bg_color)
        btn_frame.pack(pady=5)

        # Add Task Button
        add_btn = tk.Button(btn_frame, text="Add Task", font=self.font_style, bg="#4CAF50", fg="white", command=self.add_task)
        add_btn.pack(side=tk.LEFT, padx=5)

        # Delete Task Button
        del_btn = tk.Button(btn_frame, text="Delete Task", font=self.font_style, bg="#f44336", fg="white", command=self.delete_task)
        del_btn.pack(side=tk.LEFT, padx=5)
        
        # Mark Completed Button
        done_btn = tk.Button(btn_frame, text="Mark Done", font=self.font_style, bg="#2196F3", fg="white", command=self.complete_task)
        done_btn.pack(side=tk.LEFT, padx=5)

        # Listbox to display tasks
        self.tasks_listbox = tk.Listbox(self.root, font=self.font_style, width=40, height=15, selectmode=tk.SINGLE)
        self.tasks_listbox.pack(pady=10, padx=10)
        
        # Refresh button (to check expirations)
        refresh_btn = tk.Button(self.root, text="Refresh Status", command=self.update_listbox)
        refresh_btn.pack(pady=5)

    def load_tasks(self):
        """Loads tasks from the JSON file."""
        if not os.path.exists(TASKS_FILE):
            return []
        try:
            with open(TASKS_FILE, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return []

    def save_tasks(self):
        """Saves current tasks to the JSON file."""
        try:
            with open(TASKS_FILE, 'w') as file:
                json.dump(self.tasks, file, indent=4)
        except IOError:
            messagebox.showerror("Error", "Could not save tasks.")

    def update_listbox(self):
        """Refreshes the listbox to show current tasks and color codes expired ones."""
        self.tasks_listbox.delete(0, tk.END)  # Clear current list
        for i, task in enumerate(self.tasks):
            status = "[x] " if task["completed"] else "[ ] "
            title = task["title"]
            due_date = task.get("due_date", "")
            
            display_text = f"{status}{title}"
            if due_date:
                display_text += f" (Due: {due_date})"

            self.tasks_listbox.insert(tk.END, display_text)
            
            # Determine color
            fg_color = "black"
            if task["completed"]:
                fg_color = "gray"
            elif due_date:
                try:
                    due_dt = datetime.strptime(due_date, "%Y-%m-%d %H:%M")
                    if datetime.now() > due_dt:
                        fg_color = "red" # Expired!
                except ValueError:
                    pass # Invalid date string
            
            self.tasks_listbox.itemconfig(i, {'fg': fg_color})

    def add_task(self):
        """Adds a new task from the entry boxes."""
        task_text = self.task_entry.get().strip()
        due_text = self.due_entry.get().strip()
        
        if task_text:
            new_task = {"title": task_text, "completed": False, "due_date": due_text}
            self.tasks.append(new_task)
            self.save_tasks()
            self.update_listbox()
            self.task_entry.delete(0, tk.END)  # Clear entry box
            self.due_entry.delete(0, tk.END)   # Clear due date box
        else:
            messagebox.showwarning("Warning", "You must enter a task description.")

    def delete_task(self):
        """Deletes the selected task."""
        try:
            selected_index = self.tasks_listbox.curselection()[0]
            del self.tasks[selected_index]
            self.save_tasks()
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def complete_task(self):
        """Marks the selected task as completed."""
        try:
            selected_index = self.tasks_listbox.curselection()[0]
            self.tasks[selected_index]["completed"] = True
            self.save_tasks()
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to mark as done.")

if __name__ == "__main__":
    # Create the main window
    root = tk.Tk()
    # Create the application instance
    app = TodoApp(root)
    # Run the main event loop
    root.mainloop()
