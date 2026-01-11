"""
Integration tests for the CLI interface in the Todo In-Memory Python Console App
"""

import pytest
from todo_app.cli.menu import Menu
from todo_app.services.task_service import TaskService


def test_view_tasks_integration():
    """Test the integration of viewing tasks through the CLI."""
    menu = Menu()

    # Add some tasks
    menu.task_service.add_task("Task 1", "Description 1")
    menu.task_service.add_task("Task 2", "Description 2")

    # Get all tasks to verify they exist
    tasks = menu.task_service.get_all_tasks()
    assert len(tasks) == 2


def test_add_and_view_task_integration():
    """Test the integration of adding and then viewing a task."""
    menu = Menu()

    # Add a task
    original_task = menu.task_service.add_task("Test Task", "Test Description")

    # Retrieve all tasks
    tasks = menu.task_service.get_all_tasks()

    # Verify the task was added
    assert len(tasks) == 1
    assert tasks[0].title == "Test Task"
    assert tasks[0].description == "Test Description"
    assert tasks[0].id == original_task.id


def test_empty_task_list_integration():
    """Test the integration when viewing an empty task list."""
    menu = Menu()

    # Verify no tasks exist initially
    tasks = menu.task_service.get_all_tasks()
    assert len(tasks) == 0


def test_mark_complete_view_integration():
    """Test the integration of marking a task complete and viewing it."""
    menu = Menu()

    # Add a task
    task = menu.task_service.add_task("Test Task", "Test Description")

    # Verify it's initially incomplete
    assert task.completed == False

    # Toggle completion
    updated_task = menu.task_service.toggle_task_completion(task.id)

    # Verify it's now complete
    assert updated_task.completed == True

    # Get all tasks and verify the change
    tasks = menu.task_service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].completed == True


def test_cli_toggle_task_completion():
    """Test the CLI integration for toggling task completion."""
    menu = Menu()

    # Add a task
    task = menu.task_service.add_task("Test Task", "Test Description")

    # Initially incomplete
    assert task.completed == False

    # Toggle completion via service
    menu.task_service.toggle_task_completion(task.id)

    # Verify it's now complete
    assert task.completed == True

    # Toggle back to incomplete
    menu.task_service.toggle_task_completion(task.id)

    # Verify it's now incomplete
    assert task.completed == False


def test_cli_toggle_nonexistent_task():
    """Test the CLI integration for toggling a non-existent task."""
    menu = Menu()

    # Try to toggle completion for a non-existent task
    result = menu.task_service.toggle_task_completion(999)

    # Verify the result is None
    assert result is None


def test_cli_update_task():
    """Test the CLI integration for updating a task."""
    menu = Menu()

    # Add a task
    original_task = menu.task_service.add_task("Original Title", "Original Description")

    # Update the task via service
    updated_task = menu.task_service.update_task(original_task.id, "New Title", "New Description")

    # Verify the update
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_cli_update_nonexistent_task():
    """Test the CLI integration for updating a non-existent task."""
    menu = Menu()

    # Try to update a non-existent task
    result = menu.task_service.update_task(999, "New Title", "New Description")

    # Verify the result is None
    assert result is None


def test_cli_delete_task():
    """Test the CLI integration for deleting a task."""
    menu = Menu()

    # Add a task
    task = menu.task_service.add_task("Title to Delete", "Description to Delete")

    # Verify the task exists
    assert len(menu.task_service.get_all_tasks()) == 1
    assert menu.task_service.get_task_by_id(task.id) is not None

    # Delete the task via service
    result = menu.task_service.delete_task(task.id)

    # Verify the deletion
    assert result is True
    assert len(menu.task_service.get_all_tasks()) == 0
    assert menu.task_service.get_task_by_id(task.id) is None


def test_cli_delete_nonexistent_task():
    """Test the CLI integration for deleting a non-existent task."""
    menu = Menu()

    # Try to delete a non-existent task
    result = menu.task_service.delete_task(999)

    # Verify the result
    assert result is False