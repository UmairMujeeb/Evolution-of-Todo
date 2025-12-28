from typing import Optional
from todo_app.services.task_service import TaskService


class CLIInterface:
    """
    Console interface for interacting with the todo application.
    """
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the CLI interface with a task service.
        
        Args:
            task_service (TaskService): The task service to use
        """
        self.task_service = task_service

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\nTodo App - Main Menu")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")

    def add_task(self):
        """
        Add a new task through the CLI.
        """
        title = input("Enter task title: ").strip()
        if not title:
            print("Title cannot be empty!")
            return

        description = input("Enter task description (optional): ").strip()
        task = self.task_service.add_task(title, description)
        print(f"Task added with ID {task.id}")

    def list_tasks(self):
        """
        List all tasks through the CLI.
        """
        tasks = self.task_service.list_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\nTasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{status} [{task.id}] {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
            print(f"    Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    def update_task(self):
        """
        Update a task through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found!")
            return

        title = input(f"Enter new title (current: {task.title}, press Enter to keep current): ").strip()
        description = input(f"Enter new description (current: {task.description}, press Enter to keep current): ").strip()

        # Use current values if user didn't provide new ones
        new_title = title if title else task.title
        new_description = description if description else task.description

        updated_task = self.task_service.update_task(task_id, new_title, new_description)
        if updated_task:
            print(f"Task {task_id} updated successfully!")

    def delete_task(self):
        """
        Delete a task through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        if self.task_service.delete_task(task_id):
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Task with ID {task_id} not found!")

    def mark_task_complete(self):
        """
        Mark a task as complete through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to mark complete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.mark_task_complete(task_id)
        if task:
            print(f"Task {task_id} marked as complete!")
        else:
            print(f"Task with ID {task_id} not found!")

    def mark_task_incomplete(self):
        """
        Mark a task as incomplete through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to mark incomplete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.mark_task_incomplete(task_id)
        if task:
            print(f"Task {task_id} marked as incomplete!")
        else:
            print(f"Task with ID {task_id} not found!")

    def run(self):
        """
        Run the CLI interface.
        """
        print("Welcome to the Todo App!")
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_task_complete()
            elif choice == "6":
                self.mark_task_incomplete()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")