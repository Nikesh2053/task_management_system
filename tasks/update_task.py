
from tasks.task_manager import update_task
from tasks.task_helpers import (
    get_task_id,
    task_exists,
    get_non_empty_input,
    get_priority,
    get_due_date
)


def run_update_task():
    print("\n========== UPDATE TASK ==========")

    task_id = get_task_id()

    if not task_exists(task_id):
        print("Task not found.")
        return

    title = get_non_empty_input("Enter new title: ")
    description = get_non_empty_input("Enter new description: ")
    priority = get_priority()
    due_date = get_due_date()

    update_task(
        task_id,
        title,
        description,
        priority,
        due_date
    )

    print("\nTask updated successfully!")
