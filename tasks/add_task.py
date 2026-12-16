
from tasks.task_manager import add_task
from tasks.task_helpers import (
    get_non_empty_input,
    get_priority,
    get_due_date
)


def run_add_task():
    print("\n========== ADD NEW TASK ==========")

    title = get_non_empty_input("Enter task title: ")
    description = get_non_empty_input("Enter description: ")
    priority = get_priority()
    due_date = get_due_date()

    add_task(title, description, priority, due_date)

    print("\nTask added successfully!")
