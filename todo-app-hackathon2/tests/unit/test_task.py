"""
Unit tests for the Task model in the Todo In-Memory Python Console App
"""

import pytest
from todo_app.models.task import Task


def test_task_creation():
    """Test creating a Task instance with valid parameters."""
    task = Task(1, "Test Title", "Test Description", False)
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed == False


def test_task_creation_defaults():
    """Test creating a Task instance with default values."""
    task = Task(1, "Test Title")
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == ""
    assert task.completed == False


def test_task_str_representation():
    """Test the string representation of a task."""
    task = Task(1, "Test Title", "Test Description", False)
    expected = "[1] Test Title - Pending\n    Description: Test Description"
    assert str(task) == expected

    task.completed = True
    expected = "[1] Test Title - Completed\n    Description: Test Description"
    assert str(task) == expected


def test_task_repr_representation():
    """Test the developer-friendly representation of a task."""
    task = Task(1, "Test Title", "Test Description", False)
    expected = "Task(id=1, title='Test Title', description='Test Description', completed=False)"
    assert repr(task) == expected


def test_task_to_dict():
    """Test converting a task to a dictionary."""
    task = Task(1, "Test Title", "Test Description", True)
    expected_dict = {
        'id': 1,
        'title': 'Test Title',
        'description': 'Test Description',
        'completed': True
    }
    assert task.to_dict() == expected_dict


def test_task_from_dict():
    """Test creating a task from a dictionary."""
    data = {
        'id': 1,
        'title': 'Test Title',
        'description': 'Test Description',
        'completed': True
    }
    task = Task.from_dict(data)
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed == True


def test_task_from_dict_missing_fields():
    """Test creating a task from a dictionary with missing optional fields."""
    data = {
        'id': 1,
        'title': 'Test Title'
    }
    task = Task.from_dict(data)
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == ""
    assert task.completed == False