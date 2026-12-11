import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from python_exercises import (
    find_duplicates,
    difference_set,
    square_tuple,
    merge_dicts,
    ToDo,
    flatten_list_once,
)


def test_find_duplicates():
    assert set(find_duplicates([1, 2, 2, 3, 4, 4, 5])) == {2, 4}
    assert find_duplicates([1, 2, 3]) == []
    assert set(find_duplicates([1, 1, 1])) == {1}


def test_difference_set():
    assert difference_set({1, 2, 3}, {2, 3, 4}) == {1}
    assert difference_set({1}, {1}) == set()
    assert difference_set({1, 2}, set()) == {1, 2}


def test_square_tuple():
    assert square_tuple((1, 2, 3)) == (1, 4, 9)
    assert square_tuple(()) == ()
    assert square_tuple((-2, 0, 3)) == (4, 0, 9)


def test_merge_dicts():
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 3, "c": 4}

    assert merge_dicts(d1, d2) == {
        "a": 1, "b": 5, "c": 4
    }

    # Check that original dictionaries are unchanged
    assert d1 == {"a": 1, "b": 2}
    assert d2 == {"b": 3, "c": 4}


def test_todo_class():
    todo = ToDo()

    todo.add_task("task1")
    todo.add_task("task2")
    assert todo.list_tasks() == ["task1", "task2"]

    todo.remove_task("task1")
    assert todo.list_tasks() == ["task2"]

    # Removing a missing task should not raise an error
    todo.remove_task("unknown")
    assert todo.list_tasks() == ["task2"]


def test_todo_list_is_a_copy():
    todo = ToDo()
    todo.add_task("task1")

    tasks = todo.list_tasks()
    tasks.append("external task")

    assert todo.list_tasks() == ["task1"]


def test_flatten_list_once():
    assert flatten_list_once([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]
    assert flatten_list_once([]) == []
    assert flatten_list_once([1, [2, 3], 4]) == [1, 2, 3, 4]