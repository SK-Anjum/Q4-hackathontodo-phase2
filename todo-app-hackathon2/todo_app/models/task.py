"""
Task model for the Todo In-Memory Python Console App
Represents a single todo item with id, title, description, and completion status
"""

from typing import Optional


class Task:
    """
    Represents a single todo item with id, title, description, and completion status.

    Attributes:
        id (int): Unique integer assigned automatically
        title (str): Short text description (required)
        description (str): Detailed text (optional)
        completed (bool): Boolean status (true/false)
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique integer for the task
            title (str): Required title for the task
            description (str): Optional description for the task
            completed (bool): Completion status, defaults to False
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """
        String representation of the task for display purposes.

        Returns:
            str: Formatted string representation of the task
        """
        status = "Completed" if self.completed else "Pending"
        return f"[{self.id}] {self.title} - {status}\n    Description: {self.description if self.description else '(No description)'}"

    def __repr__(self) -> str:
        """
        Developer-friendly representation of the task.

        Returns:
            str: Representation of the task object
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Task instance from a dictionary.

        Args:
            data (dict): Dictionary containing task data

        Returns:
            Task: New Task instance
        """
        return cls(
            task_id=data['id'],
            title=data['title'],
            description=data.get('description', ''),
            completed=data.get('completed', False)
        )