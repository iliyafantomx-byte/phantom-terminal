from .storage import load_tasks, save_tasks

def add_task(title):
    tasks = load_tasks()
    new_task = {
        "id": len(tasks) + 1 if not tasks else max(t["id"] for t in tasks) + 1,
        "title": title,
        "done": False
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return new_task

def list_tasks():
    return load_tasks()

def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return True
    return False

def remove_task(task_id):
    tasks = load_tasks()
    filtered = [t for t in tasks if t["id"] != task_id]
    if len(tasks) != len(filtered):
        save_tasks(filtered)
        return True
    return False
