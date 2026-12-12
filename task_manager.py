tasks = []

def add_task(title):
    if not title:
        raise ValueError("Task title cannot be empty")

    task = {
        "title": title,
        "completed": False
    }

    tasks.append(task)
    return task


def complete_task(index):
    if index < 0 or index >= len(tasks):
        raise IndexError("Invalid task index")

    tasks[index]["completed"] = True
    return tasks[index]


def calculate_completion_rate():
    if not tasks:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100


def get_pending_tasks():
    return [task for task in tasks if not task["completed"]]
