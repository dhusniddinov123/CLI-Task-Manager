import os
import json 

def add_task(tasks, title):
    if tasks:
        new_id = tasks[-1]["id"] + 1
    else:
        new_id = 1
    task = {
        "id": new_id,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    return tasks

def view_tasks(tasks):
    if not tasks:
        print("No tasks yet")
        return
    print("\n -------- Your Tasks ------")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{status} {task['id']}. {task['title']}")

def mark_as_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print(f"Task {task_id} marked as done")
            return True
    print("Task not found")

def delete_task(tasks, task_id):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            print(f"Task {task_id} deleted")
            return True
    print("Task not found")

def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=4)

def load_tasks(filename="tasks.json"):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            tasks = json.load(f)
        return tasks
    return []


def main():
    tasks = load_tasks()

    if tasks:
        print("Loaded previous tasks:")
        view_tasks(tasks)

    while True:
        print("\n1.Add Task")
        print("2.See Tasks")
        print("3.Mark task as done")
        print("4.Delete task")
        print("5.Exit")

        choice = input("Choose: ")

        if not choice.isdigit():
            print("Enter valid number")
            return
        else:
            choice = int(choice)

        match choice:
            case 1:
                task = input("Enter task: ")
                add_task(tasks, task)
                save_tasks(tasks)
                print("Task added successfully")
            case 2:
                view_tasks(tasks)
            case 3:
                print("\nAll tasks:")
                view_tasks(tasks)
                task_id = input("Enter which task you want mark as done: ")
                if task_id.isdigit():
                    if mark_as_done(tasks, int(task_id)):
                        save_tasks(tasks)
                else:
                    print("Enter valid number")
            case 4:
                print("\nAll tasks:")
                view_tasks(tasks)
                task_id = input("Enter which task you want to delete: ")
                if task_id.isdigit():    
                    if delete_task(tasks, int(task_id)):
                        save_tasks(tasks)
                else:
                    print("Enter valid task id")
            case 5:
                print("\nGoodbye!")
                break
            case _:
                print("Enter valid number(1-5)")

if __name__ == "__main__":
    main()