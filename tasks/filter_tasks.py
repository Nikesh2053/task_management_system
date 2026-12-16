
from tasks.task_manager import filter_tasks
from tasks.task_helpers import (
    get_status,
    get_priority,
    display_tasks
)


def run_filter_tasks():
    print("\n========== FILTER TASKS ==========")

    filter_type = input(
        "Filter by (status / priority): "
    ).strip().lower()

    if filter_type == "status":
        value = get_status()

    elif filter_type == "priority":
        value = get_priority()

    else:
        print("\nInvalid filter type.")
        print("Please enter status or priority.")
        return

    tasks = filter_tasks(filter_type, value)

    display_tasks(tasks)
