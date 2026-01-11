# API Contracts: Todo In-Memory Python Console App

## Task Operations Contract

### Add Task
- **Input**: title (string, required), description (string, optional)
- **Output**: task object with id, title, description, completed
- **Success**: Returns task with unique ID and completed=False
- **Errors**:
  - Invalid input (empty title) → "Title cannot be empty"
  - System error → "Failed to add task"

### View Tasks
- **Input**: None
- **Output**: Array of task objects
- **Success**: Returns all tasks in memory with all fields
- **Errors**: None expected

### Update Task
- **Input**: task_id (integer), title (string, optional), description (string, optional)
- **Output**: updated task object
- **Success**: Returns updated task with new values
- **Errors**:
  - Invalid task_id → "Task not found"
  - Invalid input → "Invalid update parameters"

### Delete Task
- **Input**: task_id (integer)
- **Output**: success message or error
- **Success**: Returns "Task deleted successfully"
- **Errors**:
  - Invalid task_id → "Task not found"

### Mark Complete/Incomplete
- **Input**: task_id (integer)
- **Output**: updated task object
- **Success**: Returns task with toggled completion status
- **Errors**:
  - Invalid task_id → "Task not found"

## Menu Interface Contract
- **Input**: Menu option (1-6) + any required parameters
- **Output**: Appropriate response based on operation
- **Success**: Operation completed successfully
- **Errors**: Meaningful error message displayed to user