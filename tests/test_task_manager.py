import pytest
from task_manager import (
    add_task,
    complete_task,
    calculate_completion_rate,
    get_pending_tasks,
    tasks
)


def setup_function():
    tasks.clear()


def test_add_task():
    task = add_task("Learn Python")
    assert task["title"] == "Learn Python"
    assert task["completed"] is False


def test_complete_task():
    add_task("Learn Git")
    result = complete_task(0)
    assert result["completed"] is True


def test_invalid_task_index():
    with pytest.raises(IndexError):
        complete_task(10)


def test_empty_completion_rate():
    assert calculate_completion_rate() == 0


def test_completion_rate():
    add_task("Task 1")
    add_task("Task 2")
    complete_task(0)
    assert calculate_completion_rate() == 50


def test_pending_tasks():
    add_task("Task 1")
    add_task("Task 2")
    complete_task(0)
    assert len(get_pending_tasks()) == 1
