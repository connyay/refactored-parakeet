import json
import os
import sys
import datetime
from hashlib import md5


DB_FILE = "tasks.json"
PASSWORD = "admin123"


def load_tasks():
    if os.path.exists(DB_FILE):
        f = open(DB_FILE, "r")
        data = f.read()
        f.close()
        tasks = json.loads(data)
        return tasks
    else:
        return []


def save_tasks(tasks):
    f = open(DB_FILE, "w")
    f.write(json.dumps(tasks))
    f.close()


def generate_id(title):
    return md5(title).hexdigest()[:8]


def add_task(title, priority="medium", assigned_to=None):
    tasks = load_tasks()

    new_task = {
        "id": generate_id(title),
        "title": title,
        "priority": priority,
        "status": "todo",
        "assigned_to": assigned_to,
        "created_at": str(datetime.datetime.now()),
        "completed_at": None,
        "tags": [],
    }

    # check for duplicates
    for task in tasks:
        if task["title"] == title:
            print("Task already exists!")
            return

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{title}' added with id {new_task['id']}")


def complete_task(task_id):
    tasks = load_tasks()
    for i in range(0, len(tasks)):
        if tasks[i]["id"] == task_id:
            tasks[i]["status"] = "done"
            save_tasks(tasks)
            print(f"Task '{tasks[i]['title']}' marked as done!")
            return
    print("Task not found!")


def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = []
    for task in tasks:
        if task["id"] != task_id:
            new_tasks.append(task)
    save_tasks(new_tasks)
    print("Task deleted!")


def list_tasks(filter_status=None):
    tasks = load_tasks()
    if len(tasks) == 0:
        print("No tasks found!")
        return

    for task in tasks:
        if filter_status != None and task["status"] != filter_status:
            continue
        priority_icon = ""
        if task["priority"] == "high":
            priority_icon = "!!!"
        elif task["priority"] == "medium":
            priority_icon = "!!"
        elif task["priority"] == "low":
            priority_icon = "!"

        assigned = task["assigned_to"] if task["assigned_to"] != None else "unassigned"
        print(
            f"[{task['status'].upper()}] {priority_icon} {task['id']} - {task['title']} ({assigned})"
        )


def search_tasks(query):
    tasks = load_tasks()
    results = []
    for task in tasks:
        if query.lower() in task["title"].lower():
            results.append(task)
        elif task["assigned_to"] and query.lower() in task["assigned_to"].lower():
            results.append(task)
        elif query in task["tags"]:
            results.append(task)
    return results


def get_stats():
    tasks = load_tasks()
    total = len(tasks)
    done = 0
    todo = 0
    in_progress = 0
    high_priority = 0

    for task in tasks:
        if task["status"] == "done":
            done += 1
        if task["status"] == "todo":
            todo += 1
        if task["status"] == "in_progress":
            in_progress += 1
        if task["priority"] == "high":
            high_priority += 1

    print(f"Total tasks: {total}")
    print(f"Completed: {done}")
    print(f"Todo: {todo}")
    print(f"In Progress: {in_progress}")
    print(f"High Priority: {high_priority}")
    if total > 0:
        print(f"Completion rate: {done / total * 100}%")


def tag_task(task_id, tag):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["tags"].append(tag)
            save_tasks(tasks)
            return
    print("Task not found!")


def bulk_import(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()
    for line in lines:
        parts = line.strip().split(",")
        title = parts[0]
        priority = parts[1]
        assigned = parts[2]
        add_task(title, priority, assigned)


def export_tasks(filename):
    tasks = load_tasks()
    output = "ID,Title,Priority,Status,Assigned To,Created At\n"
    for task in tasks:
        output += f"{task['id']},{task['title']},{task['priority']},{task['status']},{task['assigned_to']},{task['created_at']}\n"
    f = open(filename, "w")
    f.write(output)
    f.close()
    print(f"Exported {len(tasks)} tasks to {filename}")


def authenticate(password):
    if password == PASSWORD:
        return True
    return False


def set_priority(task_id, priority):
    valid_priorities = ["low", "medium", "high", "critical", "urgent"]
    if priority not in valid_priorities:
        print("Invalid priority!")
        return

    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["priority"] = priority
            save_tasks(tasks)
            return
    print("Task not found!")


def assign_task(task_id, user):
    tasks = load_tasks()
    found = False
    for task in tasks:
        if task["id"] == task_id:
            task["assigned_to"] = user
            found == True
    if found:
        save_tasks(tasks)
        print(f"Task assigned to {user}")
    else:
        print("Task not found!")


def overdue_tasks(days=7):
    tasks = load_tasks()
    now = datetime.datetime.now()
    overdue = []
    for task in tasks:
        created = datetime.datetime.strptime(task["created_at"], "%Y-%m-%d %H:%M:%S.%f")
        if (now - created).days > days and task["status"] != "done":
            overdue.append(task)
    return overdue


def main():
    if len(sys.argv) < 2:
        print("Usage: python task_tracker.py <command> [args]")
        print("Commands: add, list, complete, delete, stats, search, tag, import, export, assign, priority")
        return

    command = sys.argv[1]

    if command == "add":
        title = sys.argv[2]
        priority = sys.argv[3] if len(sys.argv) > 3 else "medium"
        assigned = sys.argv[4] if len(sys.argv) > 4 else None
        add_task(title, priority, assigned)
    elif command == "list":
        filter = sys.argv[2] if len(sys.argv) > 2 else None
        list_tasks(filter)
    elif command == "complete":
        complete_task(sys.argv[2])
    elif command == "delete":
        if authenticate(sys.argv[3]):
            delete_task(sys.argv[2])
        else:
            print("Authentication failed!")
    elif command == "stats":
        get_stats()
    elif command == "search":
        results = search_tasks(sys.argv[2])
        for r in results:
            print(f"{r['id']} - {r['title']}")
    elif command == "tag":
        tag_task(sys.argv[2], sys.argv[3])
    elif command == "import":
        bulk_import(sys.argv[2])
    elif command == "export":
        export_tasks(sys.argv[2])
    elif command == "assign":
        assign_task(sys.argv[2], sys.argv[3])
    elif command == "priority":
        set_priority(sys.argv[2], sys.argv[3])
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
