
from tasks.task_manager import change_status
from tasks.task_helpers import get_task_id, task_exists, get_status


def run_change_status():
    print("\n========== CHANGE TASK STATUS ==========")

    task_id = get_task_id()

    if not task_exists(task_id):
        print("Task not found.")
        return

    status = get_status()

    change_status(task_id, status)

    print("\nTask status changed successfully!")
