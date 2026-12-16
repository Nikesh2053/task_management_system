
from tasks.storage import StorageError

from tasks.add_task import run_add_task
from tasks.view_task import run_view_tasks
from tasks.update_task import run_update_task
from tasks.complete_task import run_complete_task
from tasks.change_status import run_change_status
from tasks.delete_task import run_delete_task
from tasks.search_tasks import run_search_tasks
from tasks.filter_tasks import run_filter_tasks


def display_menu():
    print("\n" + "=" * 40)
    print("       TASK MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Change Task Status")
    print("6. Delete Task")
    print("7. Search Tasks")
    print("8. Filter Tasks")
    print("9. Exit")

    print("=" * 40)


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                run_add_task()

            elif choice == "2":
                run_view_tasks()

            elif choice == "3":
                run_update_task()

            elif choice == "4":
                run_complete_task()

            elif choice == "5":
                run_change_status()

            elif choice == "6":
                run_delete_task()

            elif choice == "7":
                run_search_tasks()

            elif choice == "8":
                run_filter_tasks()

            elif choice == "9":
                print("\nThank you for using Task Management System!")
                break

            else:
                print("\nInvalid choice. Please select 1-9.")

        except StorageError as error:
            print(f"\nStorage Error: {error}")

        except KeyboardInterrupt:
            print("\n\nOperation interrupted. Returning to menu.")

        except Exception as error:
            print(f"\nAn unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
