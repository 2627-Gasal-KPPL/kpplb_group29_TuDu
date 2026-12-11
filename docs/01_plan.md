# Project Plan: TuDu

## 1. Project Overview

- **Project Name:** TuDu
- **Project Type:** Command Line Interface (CLI) Application
- **Programming Language:** Python
- **Data Storage:** JSON
- **SDLC Method:** Waterfall

TuDu is a simple command-line application that helps students manage their tasks through the terminal.

## 2. Problem and Users

Students often have assignments from several courses with different deadlines. When these assignments are not recorded properly, students may forget to complete some of them.

TuDu is intended for students who need a simple way to record and manage their tasks through a terminal application.

## 3. Project Objectives

The objectives of TuDu are:
- Allow users to add and record tasks.
- Allow users to view their task list.
- Allow users to mark tasks as completed.
- Allow users to delete tasks.
- Allow users to search for tasks by title.
- Preserve task data between application sessions using a JSON file.

## 4. SDLC Method

The project will use the **Waterfall** method. This method is selected because the project has a small scope and its initial features can be identified before implementation.

The team will work through the following stages in order:

1. Plan
2. Requirements
3. Use Case
4. Design
5. Code
6. Test

The output of each stage will be reviewed before the team proceeds to the next stage. If implementation or testing reveals a necessary change, the relevant project document will also be updated.

## 5. Team Members and Responsibilities

| Member | Student ID | Main Responsibilities |
|---|---|---|
| Earlang Rangga Purwanto | 5025251054 | Coordinate the project plan; draft and review requirements; implement add-task, list-task, and search-task functionality. |
| Ferdyan Dimas Satria | 5025251034 | Draft and review use-case documentation; prepare the use-case diagram; implement mark-done, delete-task, and JSON save/load functionality. |

**Shared responsibilities:**
- Review each other's documents and code.
- Integrate the application features.
- Test the complete application, including invalid input and edge cases.
- Fix bugs and rerun failed tests.
- Prepare the README and presentation slides.
- Ensure both members can explain the complete project.

The responsibilities above identify each member's initial focus. Both members will participate in every SDLC stage.

## 6. Project Schedule

The schedule below is planned as a 14-day work period. The team will adjust the day numbers if the evaluator's actual deadline requires it.

| Day | Stage | Planned Activities | Expected Output |
|---|---|---|---|
| 1 | Plan | Confirm project scope, members, method, and schedule | `01_plan.md` |
| 2–3 | Requirements | Identify and review clear, testable requirements | `02_requirements.md` |
| 4–5 | Use Case | Identify actors and use cases; create diagram and descriptions | `03_use_case/` |
| 6 | Design | Define CLI commands, JSON data format, and code structure | `04_design.md` |
| 7–10 | Code | Implement and integrate the planned features | Source code in `src/` |
| 11–12 | Test | Run test cases, record actual results, fix bugs, and retest | `05_testing.md` |
| 13 | Documentation | Complete usage instructions and review project files | `README.md` |
| 14 | Presentation and Final Check | Prepare slides and check the repository and application | `slides.pdf` |

## 7. Project Scope

TuDu will provide these main features:

1. **Add Task:** Add a task with a title.
2. **List Tasks:** Display the tasks stored by the application.
3. **Mark Task as Done:** Mark a selected task as completed.
4. **Delete Task:** Delete a selected task.
5. **Search Task:** Find tasks using a word or phrase in the task title.

Task data will be stored in a JSON file and loaded when the application starts.

## 8. Expected Outcome

The expected outcome is a CLI application that runs in a terminal, provides at least four use cases, stores task data in JSON, and gives clear feedback when users enter invalid input.

The project repository will also contain the SDLC documents, source code, README, testing results, and presentation slides required by the course.
