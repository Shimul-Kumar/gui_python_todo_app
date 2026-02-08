import os
import json


class TodoModel:
    def __init__(self, filename="todo_list.json"):
        self.TODO_FILE = filename

    def load_list(self):
        """Load todo list from JSON file"""
        if os.path.exists(self.TODO_FILE):
            try:
                with open(self.TODO_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return {}
        return {}

    def save_list(self, todo_list):
        """Save todo list to JSON file"""
        with open(self.TODO_FILE, "w", encoding="utf-8") as f:
            json.dump(todo_list, f, indent=2, ensure_ascii=False)

    def next_id(self, todo_list):
        """Generate next unique ID for a task"""
        if not todo_list:
            return "1"
        try:
            max_id = max(int(k) for k in todo_list.keys())
            return str(max_id + 1)
        except ValueError:
            # If keys are not integers, find max numeric key
            numeric_keys = [int(k) for k in todo_list.keys() if k.isdigit()]
            return str(max(numeric_keys) + 1) if numeric_keys else "1"

    def add_task(self, todo_list, task_text):
        """Add a new task to the list"""
        if not task_text.strip():
            return None, "Task can't be empty."

        task_id = self.next_id(todo_list)
        todo_list[task_id] = task_text.strip()
        self.save_list(todo_list)
        return task_id, f"Added task {task_id}: {task_text.strip()}"

    def remove_task(self, todo_list, task_id):
        """Remove a task from the list"""
        if task_id not in todo_list:
            return False, f"Task {task_id} not found."

        removed_task = todo_list.pop(task_id)
        self.save_list(todo_list)
        return True, f"Removed task {task_id}: {removed_task}"

    def get_all_tasks(self, todo_list):
        """Get all tasks as a list of (id, task) tuples"""
        return [(task_id, task) for task_id, task in todo_list.items()]