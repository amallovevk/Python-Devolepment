import json
import os

FILE_NAME = "tasks.json"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)

def load_tasks():
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("\n---- Your Tasks ----")
    for i, t in enumerate(tasks, 1):
        status = "✔ Done" if t["completed"] else "❌ Pending"
        print(f"{i}. {t['task']} - {status}")
    print()

def delete_task(index):
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print("Error: Invalid task number!")
        return
    tasks.pop(index - 1)
    save_tasks(tasks)
    print("Task deleted successfully!")

def mark_done(index):
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print("Error: Invalid task number!")
        return
    tasks[index - 1]["completed"] = True
    save_tasks(tasks)
    print("Task marked as completed!")

# --- MENU ---
while True:
    print("\n---- TO-DO LIST ----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark as Done")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        add_task(task)
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        index = int(input("Enter task number to delete: "))
        delete_task(index)
    elif choice == '4':
        index = int(input("Enter task number to mark done: "))
        mark_done(index)
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
