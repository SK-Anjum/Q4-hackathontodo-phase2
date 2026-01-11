---
description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as specified in the feature requirements for proper validation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app/` for source code, `tests/` at repository root
- Paths based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: todo_app/, tests/, todo_app/models/, todo_app/services/, todo_app/cli/
- [x] T002 [P] Create basic Python project files: __init__.py in each directory
- [x] T003 Initialize requirements.txt with project dependencies (if any beyond standard library)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task model in todo_app/models/task.py with id, title, description, completed fields
- [x] T005 Create in-memory storage mechanism for tasks using Python list/dict in todo_app/services/task_service.py
- [x] T006 Set up unique ID auto-increment system in todo_app/services/task_service.py
- [x] T007 [P] Create error handling and validation utilities in todo_app/utils/validators.py
- [x] T008 Create base service interface for task operations in todo_app/services/task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with required title and optional description, assigning unique ID and defaulting to incomplete status

**Independent Test**: Launch application, select "Add Task", enter a title and description, verify task appears in list with unique ID and "Pending" status

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Contract test for add task functionality in tests/contract/test_task_contract.py
- [x] T010 [P] [US1] Unit test for Task model creation in tests/unit/test_task.py
- [x] T011 [P] [US1] Unit test for task service add functionality in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Implement Task model validation for required title in todo_app/models/task.py
- [x] T013 [US1] Implement add_task method in todo_app/services/task_service.py
- [x] T014 [US1] Create CLI function for adding tasks in todo_app/cli/menu.py
- [x] T015 [US1] Add input validation for add task operation in todo_app/cli/menu.py
- [x] T016 [US1] Implement error handling for empty title in todo_app/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to see all tasks with ID, title, description, and completion status (Completed/Pending)

**Independent Test**: Add some tasks, select "View Tasks", verify all tasks are displayed with appropriate information

### Tests for User Story 2 ⚠️

- [x] T017 [P] [US2] Contract test for view tasks functionality in tests/contract/test_task_contract.py
- [x] T018 [P] [US2] Unit test for task service view functionality in tests/unit/test_task_service.py
- [x] T019 [P] [US2] Integration test for viewing tasks in tests/integration/test_cli.py

### Implementation for User Story 2

- [x] T020 [P] [US2] Implement get_all_tasks method in todo_app/services/task_service.py
- [x] T021 [US2] Create CLI function for viewing tasks in todo_app/cli/menu.py
- [x] T022 [US2] Format task display with ID, title, status, and description in todo_app/cli/menu.py
- [x] T023 [US2] Handle empty task list scenario with appropriate message in todo_app/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to update the status of a task by toggling its completion state using task ID

**Independent Test**: Create a task, mark it complete, verify status changes, then mark it incomplete again

### Tests for User Story 3 ⚠️

- [x] T024 [P] [US3] Contract test for mark task completion in tests/contract/test_task_contract.py
- [x] T025 [P] [US3] Unit test for task service mark completion in tests/unit/test_task_service.py
- [x] T026 [P] [US3] Integration test for mark complete/incomplete in tests/integration/test_cli.py

### Implementation for User Story 3

- [x] T027 [P] [US3] Implement toggle_task_completion method in todo_app/services/task_service.py
- [x] T028 [US3] Create CLI function for marking task completion in todo_app/cli/menu.py
- [x] T029 [US3] Add validation for task existence before toggling status in todo_app/cli/menu.py
- [x] T030 [US3] Handle invalid task ID gracefully with error message in todo_app/cli/menu.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Allow users to modify the title and/or description of an existing task using its ID

**Independent Test**: Create a task, update its title/description, verify changes are reflected

### Tests for User Story 4 ⚠️

- [x] T031 [P] [US4] Contract test for update task functionality in tests/contract/test_task_contract.py
- [x] T032 [P] [US4] Unit test for task service update functionality in tests/unit/test_task_service.py
- [x] T033 [P] [US4] Integration test for updating tasks in tests/integration/test_cli.py

### Implementation for User Story 4

- [x] T034 [P] [US4] Implement update_task method in todo_app/services/task_service.py
- [x] T035 [US4] Create CLI function for updating tasks in todo_app/cli/menu.py
- [x] T036 [US4] Add input validation for update operation in todo_app/cli/menu.py
- [x] T037 [US4] Handle invalid task ID gracefully with error message in todo_app/cli/menu.py

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Allow users to remove a task from memory using its ID

**Independent Test**: Create a task, delete it, verify it no longer appears in the task list

### Tests for User Story 5 ⚠️

- [x] T038 [P] [US5] Contract test for delete task functionality in tests/contract/test_task_contract.py
- [x] T039 [P] [US5] Unit test for task service delete functionality in tests/unit/test_task_service.py
- [x] T040 [P] [US5] Integration test for deleting tasks in tests/integration/test_cli.py

### Implementation for User Story 5

- [x] T041 [P] [US5] Implement delete_task method in todo_app/services/task_service.py
- [x] T042 [US5] Create CLI function for deleting tasks in todo_app/cli/menu.py
- [x] T043 [US5] Handle invalid task ID gracefully with error message in todo_app/cli/menu.py
- [x] T044 [US5] Confirm deletion before removing task in todo_app/cli/menu.py

---

## Phase 8: Console Menu Integration (Priority: P1)

**Goal**: Create the main menu interface with all required options and input validation

**Independent Test**: Launch application, navigate through all menu options, verify all operations work as expected

### Tests for Console Menu ⚠️

- [x] T045 [P] Integration test for main menu functionality in tests/integration/test_cli.py
- [x] T046 [P] Contract test for menu interface in tests/contract/test_menu_contract.py

### Implementation for Console Menu

- [x] T047 Create main menu loop in todo_app/main.py with all 6 options
- [x] T048 Implement menu navigation and input validation in todo_app/main.py
- [x] T049 Add error handling for invalid menu inputs in todo_app/main.py
- [x] T050 Create exit functionality that gracefully terminates the application in todo_app/main.py

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T051 [P] Documentation updates in README.md
- [x] T052 Input validation improvements across all user stories in todo_app/cli/menu.py
- [x] T053 Error message consistency across all operations in todo_app/cli/menu.py
- [x] T054 [P] Additional unit tests in tests/unit/
- [x] T055 Code cleanup and refactoring
- [x] T056 Run quickstart.md validation to ensure all functionality works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **Console Menu Integration (P1)**: Can start after Foundational (Phase 2) - Depends on all user story implementations

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for add task functionality in tests/contract/test_task_contract.py"
Task: "Unit test for Task model creation in tests/unit/test_task.py"
Task: "Unit test for task service add functionality in tests/unit/test_task_service.py"

# Launch all implementation for User Story 1 together:
Task: "Implement Task model validation for required title in todo_app/models/task.py"
Task: "Implement add_task method in todo_app/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1, 2, and Menu Integration)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. Complete Phase 8: Console Menu Integration
6. **STOP and VALIDATE**: Test basic add/view functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Stories 1 & 2 + Menu → Test independently → Deploy/Demo (MVP!)
3. Add User Story 3 → Test independently → Deploy/Demo
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 5 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Stories 4 & 5 + Menu Integration
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence