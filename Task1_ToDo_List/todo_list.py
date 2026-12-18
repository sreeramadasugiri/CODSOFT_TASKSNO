
# CodSoft Task 1 - To-Do List Application

import json
import os


# File to store tasks
FILE_NAME = "tasks.json"


# Load tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read tasks file. Starting with an empty list.")

    return []


# Save tasks into JSON file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


tasks = load_tasks()


def view_tasks():
    print("\n========== YOUR TASKS ==========")

    if not tasks:
        print("No tasks available.")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(index, ".", task["title"], "-", status)


def add_task():
    title = input("Enter your task: ")

    if title.strip():
        task = {
            "title": title,
            "completed": False
        }

        tasks.append(task)
        save_tasks()
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")



def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")



def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to update: "))

        if 1 <= task_number <= len(tasks):
            new_title = input("Enter new task description: ").strip()

            if new_title:
                tasks[task_number - 1]["title"] = new_title
                save_tasks()
                print("Task updated successfully!")
            else:
                print("Task description cannot be empty.")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(tasks):

            removed_task = tasks.pop(task_number - 1)
            save_tasks()
            print("Task deleted successfully!")
            print("Deleted task:", removed_task["title"])

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    while True:
        print("\n===== TO-DO LIST APPLICATION =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks()

        elif choice == "2":
            add_task()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            update_task()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
