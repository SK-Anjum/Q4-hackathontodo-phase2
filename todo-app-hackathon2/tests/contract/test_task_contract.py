"""
Contract tests for task operations in the Todo In-Memory Python Console App
"""

import pytest
from todo_app.services.task_service import TaskService


def test_add_task_contract():
    """Test the contract for add task functionality."""
    service = TaskService()

    # Test adding a task with title and description
    task = service.add_task("Test Title", "Test Description")

    # Verify contract requirements
    assert hasattr(task, 'id') and isinstance(task.id, int) and task.id > 0
    assert hasattr(task, 'title') and task.title == "Test Title"
    assert hasattr(task, 'description') and task.description == "Test Description"
    assert hasattr(task, 'completed') and task.completed == False

    # Verify the task is stored in the service
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 1
    assert all_tasks[0].id == task.id


def test_add_task_without_description_contract():
    """Test the contract for adding a task without description."""
    service = TaskService()

    # Test adding a task with only a title
    task = service.add_task("Test Title")

    # Verify contract requirements
    assert hasattr(task, 'id') and isinstance(task.id, int) and task.id > 0
    assert hasattr(task, 'title') and task.title == "Test Title"
    assert hasattr(task, 'description') and task.description == ""
    assert hasattr(task, 'completed') and task.completed == False


def test_add_task_empty_title_contract():
    """Test the contract for add task with empty title (should raise error)."""
    service = TaskService()

    # Verify that adding a task with empty title raises ValueError
    with pytest.raises(ValueError) as exc_info:
        service.add_task("")

    assert "Title cannot be empty" in str(exc_info.value)


def test_add_task_whitespace_title_contract():
    """Test the contract for add task with whitespace-only title (should raise error)."""
    service = TaskService()

    # Verify that adding a task with whitespace-only title raises ValueError
    with pytest.raises(ValueError) as exc_info:
        service.add_task("   ")

    assert "Title cannot be empty" in str(exc_info.value)


def test_add_task_returns_unique_ids_contract():
    """Test the contract that each task gets a unique ID."""
    service = TaskService()

    task1 = service.add_task("Title 1")
    task2 = service.add_task("Title 2")
    task3 = service.add_task("Title 3")

    # Verify all IDs are unique
    ids = [task1.id, task2.id, task3.id]
    assert len(ids) == len(set(ids))  # All IDs should be unique

    # Verify IDs are sequential starting from 1
    assert sorted(ids) == [1, 2, 3]


def test_add_task_defaults_completed_false_contract():
    """Test the contract that new tasks have completed=False by default."""
    service = TaskService()

    task = service.add_task("Test Title")

    # Verify completed is False by default
    assert task.completed == False


def test_view_tasks_contract():
    """Test the contract for view tasks functionality."""
    service = TaskService()

    # Add some tasks
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")

    # Get all tasks
    all_tasks = service.get_all_tasks()

    # Verify contract requirements
    assert isinstance(all_tasks, list)
    assert len(all_tasks) == 2
    assert any(task.id == task1.id for task in all_tasks)
    assert any(task.id == task2.id for task in all_tasks)
    assert all(hasattr(task, 'id') and hasattr(task, 'title') and
               hasattr(task, 'description') and hasattr(task, 'completed') for task in all_tasks)


def test_view_empty_tasks_contract():
    """Test the contract for viewing tasks when there are no tasks."""
    service = TaskService()

    # Get all tasks when there are none
    all_tasks = service.get_all_tasks()

    # Verify contract requirements
    assert isinstance(all_tasks, list)
    assert len(all_tasks) == 0


def test_mark_task_complete_contract():
    """Test the contract for marking task completion functionality."""
    service = TaskService()

    # Add a task
    task = service.add_task("Test Title", "Test Description")
    assert task.completed == False  # Initially incomplete

    # Mark task as complete
    updated_task = service.toggle_task_completion(task.id)

    # Verify contract requirements
    assert updated_task is not None
    assert updated_task.id == task.id
    assert updated_task.completed == True


def test_mark_task_incomplete_contract():
    """Test the contract for marking task incomplete functionality."""
    service = TaskService()

    # Add a task and mark it complete
    task = service.add_task("Test Title", "Test Description")
    service.toggle_task_completion(task.id)
    assert task.completed == True  # Now complete

    # Mark task as incomplete
    updated_task = service.toggle_task_completion(task.id)

    # Verify contract requirements
    assert updated_task is not None
    assert updated_task.id == task.id
    assert updated_task.completed == False


def test_mark_nonexistent_task_contract():
    """Test the contract for marking completion of a non-existent task."""
    service = TaskService()

    # Try to mark completion of a task that doesn't exist
    result = service.toggle_task_completion(999)

    # Verify contract requirements
    assert result is None


def test_update_task_contract():
    """Test the contract for updating task functionality."""
    service = TaskService()

    # Add a task
    original_task = service.add_task("Original Title", "Original Description")

    # Update the task
    updated_task = service.update_task(original_task.id, "New Title", "New Description")

    # Verify contract requirements
    assert updated_task is not None
    assert updated_task.id == original_task.id  # ID should remain the same
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.completed == original_task.completed  # Completion status should remain the same


def test_update_task_partial_contract():
    """Test the contract for partially updating a task."""
    service = TaskService()

    # Add a task
    original_task = service.add_task("Original Title", "Original Description")

    # Update only the title
    updated_task = service.update_task(original_task.id, title="New Title")

    # Verify only title was updated
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"  # Description should remain unchanged

    # Update only the description
    updated_task = service.update_task(original_task.id, description="New Description")

    # Verify only description was updated
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"  # Title should remain unchanged
    assert updated_task.description == "New Description"


def test_update_nonexistent_task_contract():
    """Test the contract for updating a non-existent task."""
    service = TaskService()

    # Try to update a task that doesn't exist
    result = service.update_task(999, "New Title", "New Description")

    # Verify contract requirements
    assert result is None


def test_update_task_empty_title_contract():
    """Test the contract for updating a task with an empty title."""
    service = TaskService()

    # Add a task
    original_task = service.add_task("Original Title", "Original Description")

    # Try to update with empty title
    with pytest.raises(ValueError) as exc_info:
        service.update_task(original_task.id, "")

    # Verify the error message
    assert "Title cannot be empty" in str(exc_info.value)


def test_delete_task_contract():
    """Test the contract for deleting a task functionality."""
    service = TaskService()

    # Add a task
    task = service.add_task("Title to Delete", "Description to Delete")

    # Verify the task exists
    assert len(service.get_all_tasks()) == 1
    assert service.get_task_by_id(task.id) is not None

    # Delete the task
    result = service.delete_task(task.id)

    # Verify contract requirements
    assert result is True  # Should return True on successful deletion
    assert len(service.get_all_tasks()) == 0  # Task list should be empty
    assert service.get_task_by_id(task.id) is None  # Task should not be retrievable


def test_delete_nonexistent_task_contract():
    """Test the contract for deleting a non-existent task."""
    service = TaskService()

    # Try to delete a task that doesn't exist
    result = service.delete_task(999)

    # Verify contract requirements
    assert result is False  # Should return False when task doesn't exist