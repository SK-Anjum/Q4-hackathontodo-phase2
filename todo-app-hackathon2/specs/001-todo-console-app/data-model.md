# Data Model: Todo In-Memory Python Console App

## Task Entity

### Fields
- **id**: Integer (unique, auto-incrementing)
  - Required: Yes
  - Validation: Must be unique within the application session
  - Default: Auto-assigned as next available integer

- **title**: String
  - Required: Yes
  - Validation: Must not be empty or only whitespace
  - Max length: 500 characters
  - Default: None (must be provided by user)

- **description**: String
  - Required: No
  - Validation: Optional, can be empty
  - Max length: 2000 characters
  - Default: Empty string

- **completed**: Boolean
  - Required: Yes
  - Validation: Must be either True or False
  - Default: False (new tasks are incomplete by default)

### State Transitions
- New Task → Pending: When task is created (completed=False)
- Pending → Complete: When user marks task as complete (completed=True)
- Complete → Pending: When user marks task as incomplete (completed=False)

### Relationships
- The Task entity is independent and contains all required information within itself
- Tasks are stored in a collection (list/dictionary) within the application memory
- No foreign key relationships required for this implementation

### Validation Rules
1. Title must be provided and not empty when creating a task
2. ID must be unique within the current session
3. Completed status must be a boolean value
4. Description can be empty but must be a string if provided
5. Task must exist before attempting update/delete operations