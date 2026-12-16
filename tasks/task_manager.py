
from datetime import datetime
from tasks.storage import load_tasks, save_tasks


STATUSES = ["To Do", "In Progress", "Completed"]
PRIORITIES = ["Low", "Medium", "High"]


def generate_task_id(tasks):
    """Generate a unique task ID."""

    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


def add_task(title, description, priority, due_date):
    tasks = load_tasks()

    task = {
        "id": generate_task_id(tasks),
        "title": title,
        "description": description,
        "status": "To Do",
        "priority": priority,
        "due_date": due_date
    }

    tasks.append(task)
    save_tasks(tasks)

    return task


def view_tasks():
    return load_tasks()


def update_task(task_id, title, description, priority, due_date):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = title
            task["description"] = description
            task["priority"] = priority
            task["due_date"] = due_date

            save_tasks(tasks)
            return True

    return False


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            return True

    return False


def change_status(task_id, status):
    if status not in STATUSES:
        return False

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            save_tasks(tasks)
            return True

    return False


def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    if len(updated_tasks) == len(tasks):
        return False

    save_tasks(updated_tasks)
    return True


def search_tasks(keyword):
    tasks = load_tasks()

    return [
        task for task in tasks
        if keyword.lower() in task["title"].lower()
    ]


def filter_tasks(attribute, value):
    if attribute not in ["status", "priority"]:
        return []

    tasks = load_tasks()

    return [
        task for task in tasks
        if task[attribute].lower() == value.lower()
    ]


def validate_due_date(date_string):
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False
