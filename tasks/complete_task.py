
from tasks.task_manager import complete_task
from tasks.task_helpers import get_task_id, task_exists


def run_complete_task():
    print("\n========== MARK TASK AS COMPLETED ==========")

    task_id = get_task_id()

    if not task_exists(task_id):
        print("Task not found.")
        return

    complete_task(task_id)

    print("\nTask marked as completed!")
