# Requirements: TuDu

## 1. What the App Must Do

| ID | Requirement |
|---|---|
| R1 | The user can add a new task by entering a task title and a deadline. |
| R2 | The application requires every task to have a deadline in `YYYY-MM-DD` format. |
| R3 | The user can view all saved tasks, including each task's title, deadline, and completion status. |
| R4 | The user can mark a task as completed by selecting its task number or ID. |
| R5 | The user can delete a task by selecting its task number or ID. |
| R6 | The user can search for tasks using a word or phrase in the task title. |
| R7 | The application saves task data to a JSON file and loads the saved data when the application starts. |

## 2. Input Validation

| ID | Requirement |
|---|---|
| R8 | The application rejects an empty task title and displays a clear error message. |
| R9 | The application rejects a missing or invalid deadline and displays a clear error message. |
| R10 | The application rejects an invalid or nonexistent task number/ID when marking or deleting a task, without crashing. |

## 3. Notes and Scope

- Each task has a title, a required deadline, and a completion status.
- The deadline format is `YYYY-MM-DD`.
- The application is a command-line application and does not require a graphical interface.
- Task data is stored locally in JSON.
- Requirements will be referenced by their IDs in the use-case descriptions, design, and test documentation.
