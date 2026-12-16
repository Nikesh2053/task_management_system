
from tasks.task_manager import delete_task
from tasks.task_helpers import (
    get_task_id,
    task_exists,
    get_confirmation
)


def run_delete_task():
    print("\n========== DELETE TASK ==========")

    task_id = get_task_id()

    if not task_exists(task_id):
        print("Task not found.")
        return

    confirm = get_confirmation(
        "Are you sure you want to delete this task?"
    )

    if confirm:
        delete_task(task_id)
        print("\nTask deleted successfully!")
    else:
        print("\nDelete operation cancelled.")
