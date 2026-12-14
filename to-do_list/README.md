# To-Do List

A menu-driven Python command-line application for managing daily tasks, supporting batch task additions, 1-based task removal, completion marking, and task viewing.

Built with pure Python using no external dependencies.

## Features

1. **Add Tasks**
   - Prompts for the number of tasks to add, accepts each task in sequence, and appends them to the list.
2. **Remove Tasks**
   - Displays the current task list and removes a selected task by its 1-based position.
3. **Mark Task as Done**
   - Appends a completion indicator (`✓ ✓`) to the selected task using its 1-based position.
4. **View Tasks**
   - Displays all tasks currently stored in the list.
5. **Pre-loaded Sample Tasks**
   - Starts with 5 sample tasks so you can test viewing, marking, and removing items immediately.

## Requirements

- Python 3.x (Standard Library only — no third-party packages required)

## Setup & Usage

1. **Clone the repository and navigate to the project folder:**
   ```bash
   git clone [https://github.com/spdoshi23/python_projects.git](https://github.com/spdoshi23/python_projects.git)
   cd python_projects/To_Do_List
   ```
   *(Adjust the folder name if your directory is named differently.)*

2. **Run the script:**
   ```bash
   python todo_list.py
   ```
   *(Replace `todo_list.py` with your actual filename if different.)*

## Sample Menu

```text
====================TO-DO LIST====================
1. Add task
2. Remove task
3. Mark task as done
4. View tasks
5. Exit
Choose option:
```

## Notes

- Tasks are stored in an in-memory Python list (`lst0`), so changes persist only for the current session and reset to the default sample tasks when the program restarts.
- Task numbers for removing and marking as done use 1-based indexing (enter `1` for the first task).

## Author

**Shubham Doshi** — [@spdoshi23](https://github.com/spdoshi23)