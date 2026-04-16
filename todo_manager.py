import json
import os

FILE_NAME = "tasks.json"


# ---------- File Handling ----------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# ---------- Task Operations ----------
def add_task(tasks):
    task = input("Enter new task: ").strip()
    if task:
        tasks.append({"task": task, "done": False})
        save_tasks(tasks)
        print("✅ Task added successfully!")
    else:
        print("⚠ Task cannot be empty.")


def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks available.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✔ Done" if task["done"] else "❌ Pending"
        print(f"{i}. {task['task']} - {status}")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to delete: ")) - 1
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"🗑 Deleted: {removed['task']}")
    except (ValueError, IndexError):
        print("⚠ Invalid selection.")


def mark_done(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to mark as done: ")) - 1
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("🎉 Task marked as completed!")
    except (ValueError, IndexError):
        print("⚠ Invalid selection.")


# ---------- Menu ----------
def menu():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task Done")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("👋 Exiting program...")
            break
        else:
            print("⚠ Invalid choice.")


# ---------- Run Program ----------
if __name__ == "__main__":
    menu()