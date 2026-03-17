import os
import json 

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def add_task(tasks, title):
    if tasks:
        max_id = max(task['id'] for task in tasks)
        new_id = max_id + 1
    else:
        new_id = 1
        
    task = {
        "id": new_id,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    return tasks

def view_tasks(tasks, message="Your Tasks"):
    if not tasks:
        print("\n--- No tasks found ---")
        return
    print(f"\n -------- {message} ------")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{status} {task['id']}. {task['title']}")
    print("-" * 30)

def search_tasks(tasks):
    query = input("Search for: ").lower()
    results = [t for t in tasks if query in t['title'].lower()]
    view_tasks(results, message=f"Search results for '{query}'")

def mark_as_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print(f"✔ Task {task_id} marked as done")
            return True
    print("Task not found")
    return False

def delete_task(tasks, task_id):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            print(f"🗑 Task {task_id} deleted")
            return True
    print("Task not found")
    return False

def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=4)

def load_tasks(filename="tasks.json"):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

def main():
    tasks = load_tasks()
    clear_screen()
    print("Welcome to CLI Task Manager!")

    while True:
        print("\nMain Menu:")
        print("1. Add Task")
        print("2. See All Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Exit")

        choice = input("\nChoose (1-6): ")

        if not choice.isdigit():
            print("Invalid input! Please enter a number.")
            continue 
        
        choice = int(choice)

        match choice:
            case 1:
                task_title = input("Enter task title: ")
                add_task(tasks, task_title)
                save_tasks(tasks)
                print("Task added successfully")
            case 2:
                clear_screen()
                view_tasks(tasks)
            case 3:
                view_tasks(tasks)
                task_id = input("Enter ID to mark as done: ")
                if task_id.isdigit():
                    if mark_as_done(tasks, int(task_id)):
                        save_tasks(tasks)
                else:
                    print("Invalid ID format")
            case 4:
                view_tasks(tasks)
                task_id = input("Enter ID to delete: ")
                if task_id.isdigit():    
                    if delete_task(tasks, int(task_id)):
                        save_tasks(tasks)
                else:
                    print("Invalid ID format")
            case 5:
                search_tasks(tasks)
            case 6:
                print("\nSaving and exiting. Goodbye!")
                break
            case _:
                print("Invalid choice, please select 1-6")

if __name__ == "__main__":
    main()