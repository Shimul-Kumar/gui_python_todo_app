import tkinter as tk
from tkinter import ttk, messagebox, font


class TodoView:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo App")
        self.root.geometry("500x500")
        self.root.resizable(True, True)

        # Configure style
        self.setup_styles()

        # Create widgets
        self.create_widgets()

        # Set up event bindings
        self.setup_bindings()

    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')

        # Custom colors
        self.bg_color = "#f5f5f5"
        self.primary_color = "#4a6fa5"
        self.secondary_color = "#166088"

        # Configure styles
        style.configure("Title.TLabel",
                        font=("Segoe UI", 16, "bold"),
                        foreground=self.primary_color)

        style.configure("Task.TLabel",
                        font=("Segoe UI", 11))

        style.configure("Add.TButton",
                        padding=10,
                        font=("Segoe UI", 10, "bold"))

        style.configure("Remove.TButton",
                        padding=5,
                        font=("Segoe UI", 9))

    def create_widgets(self):
        """Create and arrange all GUI widgets"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)  # Task list area

        # Title
        title_label = ttk.Label(main_frame,
                                text="📝 Todo Application",
                                style="Title.TLabel")
        title_label.grid(row=0, column=0, pady=(0, 20))

        # Add task section
        add_frame = ttk.Frame(main_frame)
        add_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        add_frame.columnconfigure(1, weight=1)

        ttk.Label(add_frame, text="New Task:").grid(row=0, column=0, padx=(0, 10))

        self.task_entry = ttk.Entry(add_frame, font=("Segoe UI", 11))
        self.task_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))

        self.add_button = ttk.Button(add_frame,
                                     text="Add Task",
                                     style="Add.TButton",
                                     command=self.on_add_button_click)
        self.add_button.grid(row=0, column=2)

        # Task list section
        list_frame = ttk.LabelFrame(main_frame, text="Tasks", padding="10")
        list_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 20))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        # Create a frame for the listbox and scrollbar
        list_container = ttk.Frame(list_frame)
        list_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_container.columnconfigure(0, weight=1)
        list_container.rowconfigure(0, weight=1)

        # Create a scrollbar
        scrollbar = ttk.Scrollbar(list_container)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # Create listbox for tasks
        self.task_listbox = tk.Listbox(list_container,
                                       yscrollcommand=scrollbar.set,
                                       font=("Segoe UI", 11),
                                       selectbackground=self.primary_color,
                                       selectforeground="white",
                                       activestyle="none",
                                       height=15)
        self.task_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        scrollbar.config(command=self.task_listbox.yview)

        # Remove button
        self.remove_button = ttk.Button(main_frame,
                                        text="Remove Selected Task",
                                        style="Remove.TButton",
                                        command=self.on_remove_button_click)
        self.remove_button.grid(row=3, column=0, pady=(0, 10))

        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame,
                               textvariable=self.status_var,
                               relief=tk.SUNKEN,
                               anchor=tk.W,
                               padding=(5, 2))
        status_bar.grid(row=4, column=0, sticky=(tk.W, tk.E))

    def setup_bindings(self):
        """Set up keyboard bindings"""
        self.task_entry.bind('<Return>', lambda e: self.on_add_button_click())
        self.root.bind('<Delete>', lambda e: self.on_remove_button_click())
        self.root.bind('<Control-n>', lambda e: self.task_entry.focus())

    def on_add_button_click(self):
        """Handle add button click - to be connected by controller"""
        pass

    def on_remove_button_click(self):
        """Handle remove button click - to be connected by controller"""
        pass

    def get_task_text(self):
        """Get text from task entry field"""
        return self.task_entry.get()

    def clear_task_entry(self):
        """Clear the task entry field"""
        self.task_entry.delete(0, tk.END)

    def get_selected_task(self):
        """Get the selected task from listbox"""
        selection = self.task_listbox.curselection()
        if selection:
            # Extract task ID from the listbox item
            item_text = self.task_listbox.get(selection[0])
            # Format is "ID. Task text"
            if '.' in item_text:
                return item_text.split('.', 1)[0].strip()
        return None

    def update_task_list(self, tasks):
        """Update the listbox with all tasks"""
        self.task_listbox.delete(0, tk.END)

        for task_id, task_text in tasks:
            display_text = f"{task_id}. {task_text}"
            self.task_listbox.insert(tk.END, display_text)

    def set_status(self, message):
        """Update status bar message"""
        self.status_var.set(message)

    def show_error(self, title, message):
        """Show error message dialog"""
        messagebox.showerror(title, message)

    def show_info(self, title, message):
        """Show info message dialog"""
        messagebox.showinfo(title, message)

    def set_add_callback(self, callback):
        """Set callback for add button"""
        self.add_button.config(command=callback)
        self.on_add_button_click = callback

    def set_remove_callback(self, callback):
        """Set callback for remove button"""
        self.remove_button.config(command=callback)
        self.on_remove_button_click = callback