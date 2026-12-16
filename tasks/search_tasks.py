
from tasks.task_manager import search_tasks
from tasks.task_helpers import (
    get_non_empty_input,
    display_tasks
)


def run_search_tasks():
    print("\n========== SEARCH TASKS ==========")

    keyword = get_non_empty_input(
        "Enter task title to search: "
    )

    tasks = search_tasks(keyword)

    display_tasks(tasks)
