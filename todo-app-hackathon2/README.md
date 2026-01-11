# Todo In-Memory Python Console App

A simple command-line todo application that stores all tasks in memory. This application allows users to perform basic task management actions through an interactive menu interface.

## Features

- Add tasks with titles and optional descriptions
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete or incomplete
- Interactive menu-driven interface

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed: `python --version`

## Usage

To run the application:

```bash
python todo_app/main.py
```

The application will start an interactive menu where you can:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

## Project Structure

```
todo_app/
├── main.py                 # Main application entry point with menu loop
├── models/
│   └── task.py            # Task data model and management
├── services/
│   └── task_service.py    # Business logic for task operations
└── cli/
    └── menu.py            # Console menu interface and user interaction
```

tests/
├── unit/
│   ├── test_task.py       # Unit tests for Task model
│   └── test_task_service.py # Unit tests for task service functions
├── integration/
│   └── test_cli.py        # Integration tests for CLI interface
└── contract/
    └── test_task_contract.py # Contract tests for expected behaviors

## Testing

To run the tests:

```bash
pytest tests/
```

## Architecture

This application follows a clean architecture pattern with separation of concerns:

- **Models**: Define the data structures (Task model)
- **Services**: Handle business logic (TaskService)
- **CLI**: Handle user interface and interaction (Menu class)

## In-Memory Storage

All tasks are stored in memory only. When the application exits, all tasks are lost. This is by design as per the requirements.

## License

This project is open source and available under the MIT License.