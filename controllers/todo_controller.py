from tkinter import messagebox

from models.todo_model import TodoModel
from views.todo_view import TodoView


class TodoController:
    def __init__(self, root):
        self.model = TodoModel()
        self.view = TodoView(root)

        # Load initial data
        self.todo_list = self.model.load_list()

        # Connect view callbacks
        self.view.set_add_callback(self.add_task)
        self.view.set_remove_callback(self.remove_task)

        # Update view with initial data
        self.update_view()

    def update_view(self):
        """Update the view with current todo list"""
        tasks = self.model.get_all_tasks(self.todo_list)
        self.view.update_task_list(tasks)

        # Update status
        task_count = len(tasks)
        status = f"Total tasks: {task_count}"
        if task_count == 0:
            status += " - No tasks yet"
        self.view.set_status(status)

    def add_task(self):
        """Handle adding a new task"""
        task_text = self.view.get_task_text()

        if not task_text.strip():
            self.view.show_error("Input Error", "Task cannot be empty!")
            return

        # Add task using model
        task_id, message = self.model.add_task(self.todo_list, task_text)

        if task_id:
            # Success - update view
            self.view.clear_task_entry()
            self.update_view()
            self.view.show_info("Success", message)

            # Scroll to new task
            tasks = self.model.get_all_tasks(self.todo_list)
            for i, (tid, _) in enumerate(tasks):
                if tid == task_id:
                    self.view.task_listbox.see(i)
                    self.view.task_listbox.selection_clear(0, tk.END)
                    self.view.task_listbox.selection_set(i)
                    break
        else:
            self.view.show_error("Error", message)

    def remove_task(self):
        """Handle removing a selected task"""
        task_id = self.view.get_selected_task()

        if not task_id:
            self.view.show_error("Selection Error", "Please select a task to remove!")
            return

        # Confirm deletion
        task_text = self.todo_list.get(task_id, "")
        confirm = messagebox.askyesno(
            "Confirm Removal",
            f"Are you sure you want to remove task {task_id}?\n\n{task_text}"
        )

        if not confirm:
            return

        # Remove task using model
        success, message = self.model.remove_task(self.todo_list, task_id)

        if success:
            # Success - update view
            self.update_view()
            self.view.show_info("Success", message)
        else:
            self.view.show_error("Error", message)