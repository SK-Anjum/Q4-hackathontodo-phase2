# Quickstart Guide: Todo In-Memory Python Console App

## Prerequisites
- Python 3.13 or higher
- pip package manager

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed: `python --version`

## Running the Application
1. Navigate to the project root directory
2. Run the application: `python todo_app/main.py`
3. The menu-driven interface will start, showing options 1-6

## Available Commands
1. **Add Task**: Enter title (required) and description (optional)
2. **View Tasks**: Display all tasks with ID, title, description, and status
3. **Update Task**: Enter task ID and new title/description
4. **Delete Task**: Enter task ID to remove task
5. **Mark Complete/Incomplete**: Enter task ID to toggle completion status
6. **Exit**: Quit the application (all data will be lost)

## Example Usage
```
Welcome to the Todo App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
Choose an option: 1
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs
Task added successfully with ID 1.
```

## Testing
Run the test suite:
```bash
pytest tests/
```

## Development
- Source code is organized in `todo_app/` directory
- Models in `todo_app/models/`
- Business logic in `todo_app/services/`
- CLI interface in `todo_app/cli/`