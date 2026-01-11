"""
Validation utilities for the Todo In-Memory Python Console App
Contains common validation functions used throughout the application
"""


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty or only whitespace.

    Args:
        title (str): Title to validate

    Returns:
        bool: True if title is valid, False otherwise
    """
    if not title:
        return False
    if not title.strip():
        return False
    return True


def validate_task_description(description: str) -> bool:
    """
    Validate that a task description meets length requirements.
    Currently just checks that it's a string (no length limit).

    Args:
        description (str): Description to validate

    Returns:
        bool: True if description is valid, False otherwise
    """
    # For now, we just ensure it's a string
    # Additional validation can be added later if needed
    return isinstance(description, str)


def validate_task_id(task_id: int) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id (int): Task ID to validate

    Returns:
        bool: True if task ID is valid, False otherwise
    """
    return isinstance(task_id, int) and task_id > 0


def truncate_text(text: str, max_length: int) -> str:
    """
    Truncate text to a maximum length with ellipsis if necessary.

    Args:
        text (str): Text to truncate
        max_length (int): Maximum length for the text

    Returns:
        str: Truncated text with ellipsis if necessary
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."