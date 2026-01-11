"""
Menu interface for the Todo In-Memory Python Console App
Handles all user interface interactions and menu navigation
"""

from typing import Optional
from todo_app.services.task_service import TaskService
from todo_app.utils.validators import validate_task_title


class Menu:
    """
    Console menu interface for the todo application.
    Handles user input and navigation between different operations.
    """

    def __init__(self):
        """
        Initialize the menu with a task service instance.
        """
        self.task_service = TaskService()

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self) -> int:
        """
        Get and validate user menu choice.

        Returns:
            int: Valid menu choice (1-6)
        """
        while True:
            try:
                choice = int(input("Choose an option (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def add_task(self):
        """
        Handle adding a new task through user input.
        """
        print("\n--- Add New Task ---")

        while True:
            title = input("Enter task title (required): ").strip()
            if not title:
                print("Title cannot be empty. Please try again.")
                continue
            break

        description = input("Enter task description (optional, press Enter to skip): ").strip()

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self):
        """
        Display all tasks to the user.
        """
        print("\n--- View All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"[{task.id}] {task.title} - {status}")
            if task.description:
                print(f"    Description: {task.description}")
            else:
                print(f"    Description: (No description)")

    def update_task(self):
        """
        Handle updating an existing task through user input.
        """
        print("\n--- Update Task ---")

        if not self._confirm_tasks_exist():
            return

        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{task.description if task.description else '(No description)'}', press Enter to keep current): ").strip()

        # Prepare update parameters
        title_update = new_title if new_title else None
        description_update = new_description if new_description else None

        # If user pressed Enter without typing anything, don't update that field
        if new_title == "":
            title_update = task.title  # Keep existing title
        if new_description == "":
            description_update = task.description  # Keep existing description

        try:
            updated_task = self.task_service.update_task(task_id, title_update, description_update)
            if updated_task:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """
        Handle deleting a task through user input.
        """
        print("\n--- Delete Task ---")

        if not self._confirm_tasks_exist():
            return

        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        # Confirm deletion
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").lower()
        if confirm in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        else:
            print("Deletion cancelled.")

    def toggle_task_completion(self):
        """
        Handle toggling task completion status through user input.
        """
        print("\n--- Mark Task Complete/Incomplete ---")

        if not self._confirm_tasks_exist():
            return

        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        updated_task = self.task_service.toggle_task_completion(task_id)
        if updated_task:
            status = "Completed" if updated_task.completed else "Pending"
            print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Failed to update task {task_id}.")

    def _confirm_tasks_exist(self) -> bool:
        """
        Check if there are any tasks and inform the user if there are none.

        Returns:
            bool: True if tasks exist, False otherwise
        """
        if not self.task_service.get_all_tasks():
            print("No tasks available.")
            return False
        return True

    def run(self):
        """
        Main application loop that displays the menu and handles user choices.
        """
        print("Welcome to the Todo App!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_task_completion()
            elif choice == 6:
                print("Thank you for using the Todo App. Goodbye!")
                break
            else:
                print("Invalid option. Please try again.")