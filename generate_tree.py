
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
README_FILE = os.path.join(PROJECT_ROOT, "README.md")

IGNORE = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    ".idea",
    ".vscode"
}


def generate_tree(directory, prefix=""):
    items = sorted(
        [
            item for item in os.listdir(directory)
            if item not in IGNORE
            and item != "README.md"
        ],
        key=lambda x: (
            not os.path.isdir(os.path.join(directory, x)),
            x.lower()
        )
    )

    tree = ""

    for index, item in enumerate(items):
        path = os.path.join(directory, item)
        is_last = index == len(items) - 1

        connector = "└── " if is_last else "├── "
        tree += prefix + connector + item + "\n"

        if os.path.isdir(path):
            extension = "    " if is_last else "│   "
            tree += generate_tree(path, prefix + extension)

    return tree


def update_readme():
    tree = generate_tree(PROJECT_ROOT)

    if os.path.exists(README_FILE):
        with open(README_FILE, "r", encoding="utf-8") as file:
            content = file.read()
    else:
        content = "# Python Task Management System\n"

    start_marker = "<!-- PROJECT TREE START -->"
    end_marker = "<!-- PROJECT TREE END -->"

    tree_section = (
        start_marker
        + "\n```text\n"
        + os.path.basename(PROJECT_ROOT)
        + "/\n"
        + tree
        + "```\n"
        + end_marker
    )

    if start_marker in content and end_marker in content:
        start = content.index(start_marker)
        end = content.index(end_marker) + len(end_marker)

        content = (
            content[:start]
            + tree_section
            + content[end:]
        )
    else:
        content += "\n## Project Structure\n\n"
        content += tree_section + "\n"

    with open(README_FILE, "w", encoding="utf-8") as file:
        file.write(content)

    print("README.md project structure updated successfully!")


if __name__ == "__main__":
    update_readme()
