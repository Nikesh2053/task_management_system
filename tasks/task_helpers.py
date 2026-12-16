
from tasks.task_manager import STATUSES, PRIORITIES, view_tasks, validate_due_date


def get_non_empty_input(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty.")


def get_task_id():
    while True:
        try:
            task_id = int(input("Enter task ID: "))

            if task_id > 0:
                return task_id

            print("Task ID must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


def task_exists(task_id):
    return any(
        task["id"] == task_id
        for task in view_tasks()
    )


def get_priority():
    while True:
        priority = input(
            "Enter priority (Low / Medium / High): "
        ).strip().title()

        if priority in PRIORITIES:
            return priority

        print("Invalid priority. Choose Low, Medium, or High.")


def get_status():
    while True:
        status = input(
            "Enter status (To Do / In Progress / Completed): "
        ).strip().title()

        if status in STATUSES:
            return status

        print("Invalid status. Please try again.")


def get_due_date():
    while True:
        due_date = input(
            "Enter due date (YYYY-MM-DD): "
        ).strip()

        if validate_due_date(due_date):
            return due_date

        print("Invalid date. Example: 2026-12-20")


def get_confirmation(message):
    while True:
        answer = input(f"{message} (y/n): ").strip().lower()

        if answer in ["y", "yes"]:
            return True

        if answer in ["n", "no"]:
            return False

        print("Please enter y or n.")


def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n" + "-" * 100)
    print(
        f"{'ID':<5} {'TITLE':<22} {'STATUS':<15} "
        f"{'PRIORITY':<12} {'DUE DATE':<12} DESCRIPTION"
    )
    print("-" * 100)

    for task in tasks:
        print(
            f"{task['id']:<5} "
            f"{task['title'][:21]:<22} "
            f"{task['status']:<15} "
            f"{task['priority']:<12} "
            f"{task['due_date']:<12} "
            f"{task['description']}"
        )

    print("-" * 100)
