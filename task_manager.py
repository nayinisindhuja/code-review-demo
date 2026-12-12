
tasks = []

def add_task(title):
    # BUG 1: Missing validation for empty task titles
    task = {
        "title": title,
        "completed": False
    }
    tasks.append(task)
    return task


def complete_task(index):
    # BUG 2: Incorrect boundary check
    if index < 1 or index > len(tasks):
        raise IndexError("Invalid task index")

    tasks[index]["completed"] = True
    return tasks[index]


def calculate_completion_rate():
    # BUG 3: Division by zero when no tasks exist
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100


def get_pending_tasks():
    return [task for task in tasks if not task["completed"]]
