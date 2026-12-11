# python_exercises.py

# 1. Lists: Find all duplicates in a list
def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return list(duplicates)


# 2. Sets: Return elements only in the first set
def difference_set(a, b):
    return a - b


# 3. Tuples: Square all elements
def square_tuple(tpl):
    return tuple(x ** 2 for x in tpl)


# 4. Dictionaries: Merge and sum common values
def merge_dicts(d1, d2):
    result = d1.copy()

    for key, value in d2.items():
        if key in result:
            result[key] += value
        else:
            result[key] = value

    return result


# 5. OOP: Simple ToDo list
class ToDo:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks.copy()


# 6. Functions: Flatten a list one level
def flatten_list_once(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)

    return result