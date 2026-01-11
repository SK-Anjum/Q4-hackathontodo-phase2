"""
Contract tests for the menu interface in the Todo In-Memory Python Console App
"""

import pytest
from todo_app.cli.menu import Menu


def test_menu_interface_contract():
    """Test the contract for the menu interface functionality."""
    menu = Menu()

    # Verify the menu has the required methods
    assert hasattr(menu, 'display_menu')
    assert hasattr(menu, 'get_user_choice')
    assert hasattr(menu, 'add_task')
    assert hasattr(menu, 'view_tasks')
    assert hasattr(menu, 'update_task')
    assert hasattr(menu, 'delete_task')
    assert hasattr(menu, 'toggle_task_completion')
    assert hasattr(menu, 'run')


def test_menu_initialization_contract():
    """Test the contract for menu initialization."""
    menu = Menu()

    # Verify the menu is properly initialized
    assert hasattr(menu, 'task_service')
    assert menu.task_service is not None


def test_menu_run_contract():
    """Test the contract for the main menu run functionality."""
    menu = Menu()

    # Verify the run method exists and is callable
    assert callable(menu.run)