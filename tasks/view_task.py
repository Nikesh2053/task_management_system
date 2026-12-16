
from tasks.task_manager import view_tasks
from tasks.task_helpers import display_tasks


def run_view_tasks():
    print("\n========== ALL TASKS ==========")

    tasks = view_tasks()
    display_tasks(tasks)
