"""
Unit tests for the TaskService in the Todo In-Memory Python Console App
"""

import pytest
from todo_app.services.task_service import TaskService


def test_add_task_success():
    """Test successfully adding a task with title and description."""
    service = TaskService()
    task = service.add_task("Test Title", "Test Description")

    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed == False
    assert len(service.get_all_tasks()) == 1


def test_add_task_without_description():
    """Test successfully adding a task with only a title."""
    service = TaskService()
    task = service.add_task("Test Title")

    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == ""
    assert task.completed == False
    assert len(service.get_all_tasks()) == 1


def test_add_task_empty_title_error():
    """Test that adding a task with an empty title raises an error."""
    service = TaskService()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.add_task("")


def test_add_task_whitespace_title_error():
    """Test that adding a task with a whitespace-only title raises an error."""
    service = TaskService()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.add_task("   ")


def test_add_task_trims_whitespace():
    """Test that adding a task trims whitespace from title and description."""
    service = TaskService()
    task = service.add_task("  Test Title  ", "  Test Description  ")

    assert task.title == "Test Title"
    assert task.description == "Test Description"


def test_get_all_tasks():
    """Test retrieving all tasks."""
    service = TaskService()
    service.add_task("Title 1", "Description 1")
    service.add_task("Title 2", "Description 2")

    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Title 1"
    assert tasks[1].title == "Title 2"


def test_get_task_by_id():
    """Test retrieving a task by its ID."""
    service = TaskService()
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")

    retrieved_task = service.get_task_by_id(task1.id)
    assert retrieved_task is not None
    assert retrieved_task.id == task1.id
    assert retrieved_task.title == "Title 1"


def test_get_task_by_id_not_found():
    """Test retrieving a task that doesn't exist."""
    service = TaskService()
    service.add_task("Title 1", "Description 1")

    retrieved_task = service.get_task_by_id(999)
    assert retrieved_task is None


def test_update_task_success():
    """Test successfully updating a task's title and description."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    updated_task = service.update_task(original_task.id, "New Title", "New Description")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_partial():
    """Test updating only the title or description of a task."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    # Update only the title
    updated_task = service.update_task(original_task.id, title="New Title")
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"

    # Update only the description
    updated_task = service.update_task(original_task.id, description="New Description")
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_not_found():
    """Test updating a task that doesn't exist."""
    service = TaskService()
    result = service.update_task(999, "New Title")
    assert result is None


def test_update_task_empty_title_error():
    """Test that updating a task with an empty title raises an error."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.update_task(original_task.id, "")


def test_delete_task_success():
    """Test successfully deleting a task."""
    service = TaskService()
    task = service.add_task("Title", "Description")

    result = service.delete_task(task.id)
    assert result is True
    assert len(service.get_all_tasks()) == 0
    assert service.get_task_by_id(task.id) is None


def test_delete_task_not_found():
    """Test deleting a task that doesn't exist."""
    service = TaskService()
    result = service.delete_task(999)
    assert result is False


def test_toggle_task_completion():
    """Test toggling a task's completion status."""
    service = TaskService()
    task = service.add_task("Title", "Description")

    # Initially, task should be incomplete
    assert task.completed == False

    # Toggle to complete
    toggled_task = service.toggle_task_completion(task.id)
    assert toggled_task is not None
    assert toggled_task.completed == True

    # Toggle back to incomplete
    toggled_task = service.toggle_task_completion(task.id)
    assert toggled_task is not None
    assert toggled_task.completed == False


def test_toggle_task_completion_not_found():
    """Test toggling completion for a task that doesn't exist."""
    service = TaskService()
    result = service.toggle_task_completion(999)
    assert result is None


def test_unique_id_generation():
    """Test that tasks get unique IDs."""
    service = TaskService()
    task1 = service.add_task("Title 1")
    task2 = service.add_task("Title 2")
    task3 = service.add_task("Title 3")

    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3
    assert len(set([task1.id, task2.id, task3.id])) == 3  # All IDs are unique


def test_get_all_tasks_empty():
    """Test retrieving all tasks when there are none."""
    service = TaskService()
    tasks = service.get_all_tasks()

    assert isinstance(tasks, list)
    assert len(tasks) == 0


def test_get_all_tasks_multiple():
    """Test retrieving all tasks when multiple exist."""
    service = TaskService()
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")
    task3 = service.add_task("Title 3", "Description 3")

    tasks = service.get_all_tasks()

    assert isinstance(tasks, list)
    assert len(tasks) == 3
    assert any(task.id == task1.id for task in tasks)
    assert any(task.id == task2.id for task in tasks)
    assert any(task.id == task3.id for task in tasks)

    # Verify the list is a copy and not the internal storage
    original_internal_count = len(service.get_all_tasks())
    tasks.append("fake_task")
    new_internal_count = len(service.get_all_tasks())
    assert original_internal_count == new_internal_count  # Internal storage unchanged


def test_get_task_by_id():
    """Test retrieving a specific task by its ID."""
    service = TaskService()
    original_task = service.add_task("Title", "Description")

    retrieved_task = service.get_task_by_id(original_task.id)

    assert retrieved_task is not None
    assert retrieved_task.id == original_task.id
    assert retrieved_task.title == original_task.title
    assert retrieved_task.description == original_task.description
    assert retrieved_task.completed == original_task.completed


def test_get_task_by_id_not_found():
    """Test retrieving a task that doesn't exist."""
    service = TaskService()
    service.add_task("Title", "Description")

    retrieved_task = service.get_task_by_id(999)

    assert retrieved_task is None


def test_toggle_task_completion_complete():
    """Test toggling a task from incomplete to complete."""
    service = TaskService()
    task = service.add_task("Title", "Description")
    assert task.completed == False  # Initially incomplete

    toggled_task = service.toggle_task_completion(task.id)

    assert toggled_task is not None
    assert toggled_task.id == task.id
    assert toggled_task.completed == True


def test_toggle_task_completion_incomplete():
    """Test toggling a task from complete to incomplete."""
    service = TaskService()
    task = service.add_task("Title", "Description")

    # First, mark as complete
    service.toggle_task_completion(task.id)
    assert task.completed == True  # Now complete

    # Then, mark as incomplete
    toggled_task = service.toggle_task_completion(task.id)

    assert toggled_task is not None
    assert toggled_task.id == task.id
    assert toggled_task.completed == False


def test_toggle_task_completion_not_found():
    """Test toggling completion for a task that doesn't exist."""
    service = TaskService()

    result = service.toggle_task_completion(999)

    assert result is None


def test_toggle_task_completion_multiple_tasks():
    """Test toggling completion for different tasks."""
    service = TaskService()
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")

    # Initially both are incomplete
    assert task1.completed == False
    assert task2.completed == False

    # Toggle first task to complete
    service.toggle_task_completion(task1.id)
    assert task1.completed == True
    assert task2.completed == False

    # Toggle second task to complete
    service.toggle_task_completion(task2.id)
    assert task1.completed == True
    assert task2.completed == True

    # Toggle first task back to incomplete
    service.toggle_task_completion(task1.id)
    assert task1.completed == False
    assert task2.completed == True


def test_update_task_success():
    """Test successfully updating both title and description of a task."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    updated_task = service.update_task(original_task.id, "New Title", "New Description")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.completed == original_task.completed  # Completion should remain unchanged


def test_update_task_partial():
    """Test updating only title or only description of a task."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    # Update only title
    updated_task = service.update_task(original_task.id, title="New Title")
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged

    # Update only description
    updated_task = service.update_task(original_task.id, description="New Description")
    assert updated_task.title == "New Title"  # Should remain unchanged
    assert updated_task.description == "New Description"


def test_update_task_none_values():
    """Test updating a task with None values (should not change those fields)."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    # Update with None values (should keep original values)
    updated_task = service.update_task(original_task.id, title=None, description=None)
    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Original Description"  # Should remain unchanged


def test_update_task_not_found():
    """Test updating a task that doesn't exist."""
    service = TaskService()

    result = service.update_task(999, "New Title", "New Description")

    assert result is None


def test_update_task_empty_title_error():
    """Test that updating a task with an empty title raises an error."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.update_task(original_task.id, "")


def test_update_task_whitespace_title_error():
    """Test that updating a task with a whitespace-only title raises an error."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.update_task(original_task.id, "   ")


def test_update_task_trims_whitespace():
    """Test that updating a task trims whitespace from title and description."""
    service = TaskService()
    original_task = service.add_task("Original Title", "Original Description")

    updated_task = service.update_task(original_task.id, "  New Title  ", "  New Description  ")

    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_delete_task_success():
    """Test successfully deleting a task."""
    service = TaskService()
    task = service.add_task("Title to Delete", "Description to Delete")

    # Verify the task exists
    assert len(service.get_all_tasks()) == 1
    assert service.get_task_by_id(task.id) is not None

    # Delete the task
    result = service.delete_task(task.id)

    # Verify the deletion
    assert result is True
    assert len(service.get_all_tasks()) == 0
    assert service.get_task_by_id(task.id) is None


def test_delete_task_multiple():
    """Test deleting one task from multiple tasks."""
    service = TaskService()
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")
    task3 = service.add_task("Title 3", "Description 3")

    # Verify all tasks exist
    assert len(service.get_all_tasks()) == 3

    # Delete the second task
    result = service.delete_task(task2.id)

    # Verify the deletion
    assert result is True
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert all(task.id != task2.id for task in tasks)  # task2 should not be in the list
    assert service.get_task_by_id(task2.id) is None  # task2 should not be retrievable


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist."""
    service = TaskService()
    service.add_task("Existing Title", "Existing Description")

    # Try to delete a non-existent task
    result = service.delete_task(999)

    # Verify the result
    assert result is False
    assert len(service.get_all_tasks()) == 1  # Should still have the original task


def test_delete_all_tasks():
    """Test deleting all tasks."""
    service = TaskService()
    task1 = service.add_task("Title 1", "Description 1")
    task2 = service.add_task("Title 2", "Description 2")

    # Verify tasks exist
    assert len(service.get_all_tasks()) == 2

    # Delete both tasks
    result1 = service.delete_task(task1.id)
    result2 = service.delete_task(task2.id)

    # Verify both deletions
    assert result1 is True
    assert result2 is True
    assert len(service.get_all_tasks()) == 0