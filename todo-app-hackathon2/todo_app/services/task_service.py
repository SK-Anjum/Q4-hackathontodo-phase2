"""
Task service for the Todo In-Memory Python Console App
Handles all business logic for task operations using in-memory storage
"""

from typing import List, Optional
from todo_app.models.task import Task


class TaskService:
    """
    Service class that handles all task operations with in-memory storage.
    Provides methods for adding, retrieving, updating, and deleting tasks.
    """

    def __init__(self):
        """
        Initialize the task service with an empty in-memory storage and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id = 1

    def _get_next_id(self) -> int:
        """
        Get the next available unique ID for a task.

        Returns:
            int: Next available unique ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def _find_task_index(self, task_id: int) -> int:
        """
        Find the index of a task with the given ID.

        Args:
            task_id (int): ID of the task to find

        Returns:
            int: Index of the task if found, -1 otherwise
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                return i
        return -1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title (str): Required title for the task
            description (str): Optional description for the task

        Returns:
            Task: The newly created task with assigned ID and default completion status

        Raises:
            ValueError: If title is empty or only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        task_id = self._get_next_id()
        new_task = Task(task_id, title.strip(), description.strip())
        self._tasks.append(new_task)
        return new_task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: Task if found, None otherwise
        """
        index = self._find_task_index(task_id)
        if index != -1:
            return self._tasks[index]
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task's title and/or description by its ID.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title for the task (if provided)
            description (Optional[str]): New description for the task (if provided)

        Returns:
            Optional[Task]: Updated task if found, None otherwise

        Raises:
            ValueError: If title is provided but is empty or only whitespace
        """
        index = self._find_task_index(task_id)
        if index == -1:
            return None

        task = self._tasks[index]

        # Update title if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if task was not found
        """
        index = self._find_task_index(task_id)
        if index != -1:
            self._tasks.pop(index)
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task by its ID.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            Optional[Task]: Updated task if found, None if task was not found
        """
        index = self._find_task_index(task_id)
        if index != -1:
            task = self._tasks[index]
            task.completed = not task.completed
            return task
        return None

    def get_next_id(self) -> int:
        """
        Get the next available ID without incrementing the counter.
        This is useful for showing what the next ID would be.

        Returns:
            int: The next available ID
        """
        return self._next_id