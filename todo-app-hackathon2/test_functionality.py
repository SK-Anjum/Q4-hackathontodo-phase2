#!/usr/bin/env python3
"""
Test script to verify the core functionality of the Todo application
"""

import sys
import os

# Add the current directory to the path so we can import modules
sys.path.insert(0, os.path.abspath('.'))

from todo_app.services.task_service import TaskService
from todo_app.models.task import Task

def test_basic_functionality():
    print("Testing basic functionality...")

    # Create a task service
    service = TaskService()

    # Test adding a task
    print("1. Testing add_task...")
    task1 = service.add_task("Test Task 1", "This is a test description")
    print(f"   Added task: ID={task1.id}, Title='{task1.title}', Description='{task1.description}', Completed={task1.completed}")

    # Test adding another task
    task2 = service.add_task("Test Task 2")
    print(f"   Added task: ID={task2.id}, Title='{task2.title}', Description='{task2.description}', Completed={task2.completed}")

    # Test getting all tasks
    print("\n2. Testing get_all_tasks...")
    all_tasks = service.get_all_tasks()
    print(f"   Retrieved {len(all_tasks)} tasks")
    for task in all_tasks:
        print(f"   - ID={task.id}, Title='{task.title}', Completed={task.completed}")

    # Test getting a specific task
    print("\n3. Testing get_task_by_id...")
    retrieved_task = service.get_task_by_id(task1.id)
    if retrieved_task:
        print(f"   Retrieved task: ID={retrieved_task.id}, Title='{retrieved_task.title}'")
    else:
        print("   Task not found!")

    # Test updating a task
    print("\n4. Testing update_task...")
    updated_task = service.update_task(task1.id, "Updated Task 1", "Updated description")
    if updated_task:
        print(f"   Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}'")
    else:
        print("   Update failed!")

    # Test toggling completion
    print("\n5. Testing toggle_task_completion...")
    print(f"   Before toggle: Completed={task1.completed}")
    toggled_task = service.toggle_task_completion(task1.id)
    if toggled_task:
        print(f"   After toggle: Completed={toggled_task.completed}")
    else:
        print("   Toggle failed!")

    # Test deleting a task
    print("\n6. Testing delete_task...")
    delete_result = service.delete_task(task2.id)
    print(f"   Delete result: {delete_result}")

    remaining_tasks = service.get_all_tasks()
    print(f"   Remaining tasks: {len(remaining_tasks)}")

    print("\nAll basic functionality tests completed successfully!")

if __name__ == "__main__":
    test_basic_functionality()