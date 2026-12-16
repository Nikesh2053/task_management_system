<<<<<<< HEAD


# Python Task Management System

## 1. Project Overview

The **Python Task Management System** is a command-line application developed using Python. It allows users to manage their daily tasks through a simple, interactive menu-driven interface.

The main purpose of this project is to demonstrate Python programming fundamentals, modular programming, functions, conditional statements, loops, and effective code organisation.

The application provides functionality to create, view, update, search, filter, and manage tasks.

## 2. Project Objectives

The objectives of this project are:

- To develop a simple task management application using Python.
- To implement CRUD (Create, Read, Update, Delete) operations.
- To organise application functionality into separate Python modules.
- To practise functions, loops, conditional statements, and user input handling.
- To improve code readability, reusability, and maintainability.
- To understand how to manage and document a software project using Git and GitHub.

## 3. Features

The application provides the following functionalities:

1 . Add New Task | Create and add a new task. |
2 . View All Tasks | Display all available tasks. |
3 . Update Task | Modify existing task information. |
4 .Mark as Completed | Mark a task as completed. |
5 .Change Task Status | Change the current status of a task. |
6 .Delete Task | Remove a task from the system. |
7 .Search Tasks | Search for a specific task. |
8 .Filter Tasks | Display tasks based on selected criteria. |

## 4. Technologies Used

- **Programming Language:** Python 3
- **Code Editor:** Visual Studio Code
- **Version Control:** Git
- **Repository Hosting:** GitHub
- **Documentation:** Markdown (README.md)

### Python Concepts Applied

- Variables and Data Types
- Lists and Dictionaries (where implemented)
- Functions
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`for`, `while`)
- Modular Programming
- Importing and Reusing Python Modules
- Exception Handling (where implemented)

## 5. Project Structure

The project is organised into separate modules to improve readability, maintainability, and code reusability.

```text
task_management_system/
├── data
│   └── tasks.json
├── tasks
│   ├── add_task.py
│   ├── change_status.py
│   ├── complete_task.py
│   ├── delete_task.py
│   ├── filter_tasks.py
│   ├── search_tasks.py
│   ├── storage.py
│   ├── task_helpers.py
│   ├── task_manager.py
│   ├── tasks.json
│   ├── update_task.py
│   └── view_task.py
├── generate_tree.py
└── main.py
```
<!-- PROJECT TREE END -->


## 6. Installation and Setup

### Prerequisites

- Python 3 installed on your computer.
- Git installed on your computer.
- A code editor such as Visual Studio Code.

### Step 1: Clone the repository

```bash
git clone https://github.com/Nikesh2053/task_management_system.git
```

### Step 2: Navigate to the project directory

```bash
cd task_management_system
```

### Step 3: Run the application

```bash
python main.py
```

## 7. Application Workflow

The application follows a menu-driven approach.

1. The application starts by executing `main.py`.
2. The main menu displays the available task management operations.
3. The user selects an operation.
4. The relevant Python module handles the selected functionality.
5. The application displays the result.
6. The user can continue managing tasks or exit the application.

## 8. Testing

The following functionalities should be tested:

| Test Case | Expected Result |

| Add a new task | Task should be created successfully. |
| View tasks | Available tasks should be displayed. |
| Update a task | Selected task should be updated. |
| Complete a task | Task status should change to completed. |
| Change task status | New status should be applied. |
| Delete a task | Selected task should be removed. |
| Search a task | Matching task should be displayed. |
| Filter tasks | Tasks matching the selected criteria should be displayed. |
| Invalid menu input | Application should handle invalid input appropriately. |

*Testing results should be recorded after executing the actual test cases.*

## 9. Learning Outcomes

Through this project, I aim to develop practical knowledge of:

- Designing and developing a Python application.
- Breaking a large application into smaller modules.
- Implementing CRUD operations.
- Understanding how functions and modules work together.
- Improving problem-solving and logical thinking.
- Using Git and GitHub for source code management.
- Writing technical documentation using Markdown.

## 10. Future Improvements

Possible enhancements include:

- Adding a graphical user interface (GUI).
- Implementing database integration using SQLite or PostgreSQL.
- Adding user authentication.
- Implementing task deadlines and priority levels.
- Adding automated unit testing.
- Creating task reports and summaries.

## 11. Author

**Nikesh Bhandari**

GitHub: [Nikesh2053](https://github.com/Nikesh2053)

## 12. Project Repository

GitHub Repository:

https://github.com/Nikesh2053/task_management_system

=======
# task_management_system
>>>>>>> bd3214d9a52f1f7511401cb7c2c861311cf4fe0c
