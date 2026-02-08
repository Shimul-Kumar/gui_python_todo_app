# import os
# import json
#
# TODO_FILE = "todo_list.json"
#
# def load_list():
#     if os.path.exists(TODO_FILE):
#         with open(TODO_FILE, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return {}
#
# def save_list(todo_list):
#     with open(TODO_FILE, "w", encoding="utf-8") as f:
#         json.dump(todo_list, f, indent=2, ensure_ascii=False)
#
# def next_id(todo_list):
#     if not todo_list:
#         return "1"
#     # make sure ids stay unique even after deletions
#     max_id = max(int(k) for k in todo_list.keys())
#     return str(max_id + 1)
#
# def show_tasks(todo_list):
#     if not todo_list:
#         print("No tasks yet.")
#         return
#     print("\nYour tasks:")
#     for task_id, task in todo_list.items():
#         print(f"{task_id}. {task}")
#
# def add_task(todo_list):
#     task = input("Enter task: ").strip()
#     if not task:
#         print("Task can't be empty.")
#         return
#     task_id = next_id(todo_list)
#     todo_list[task_id] = task
#     save_list(todo_list)
#     print(f"Added task {task_id}: {task}")
#
# def remove_task(todo_list):
#     show_tasks(todo_list)
#     task_id = input("Enter task id to remove: ").strip()
#     if task_id not in todo_list:
#         print(f"Task {task_id} not found.")
#         return
#     removed = todo_list.pop(task_id)
#     save_list(todo_list)
#     print(f"Removed task {task_id}: {removed}")
#
# def main():
#     todo_list = load_list()
#
#     while True:
#         print("\n--- TODO APP ---")
#         show_tasks(todo_list)
#
#         print("\nChoose an option:")
#         print("1. Add task")
#         print("2. Remove task")
#         print("3. Exit")
#         choice = input("Enter 1/2/3: ").strip()
#
#         if choice == "1":
#             add_task(todo_list)
#         elif choice == "2":
#             remove_task(todo_list)
#         elif choice == "3":
#             print("Bye!")
#             break
#         else:
#             print("Invalid choice. Please enter 1, 2, or 3.")
#
# if __name__ == "__main__":
#     main()
import tkinter as tk
from tkinter import messagebox
from controllers.todo_controller import TodoController


def main():
    try:
        # Create main window
        root = tk.Tk()

        # Create controller (which creates model and view)
        app = TodoController(root)

        # Handle window close event
        def on_closing():
            if messagebox.askokcancel("Quit", "Do you want to quit?"):
                root.destroy()

        root.protocol("WM_DELETE_WINDOW", on_closing)

        # Start the application
        root.mainloop()

    except Exception as e:
        messagebox.showerror("Fatal Error", f"Application failed to start:\n{str(e)}")
        raise


if __name__ == "__main__":
    main()