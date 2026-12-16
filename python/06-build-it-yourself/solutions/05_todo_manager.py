"""
BUILD IT 5: Todo manager (a list of records, filtering, and saving as JSON)

Run it:   python3 05_todo_manager.py
It prints which checks pass. The last line says OK only when ALL of them pass.

YOUR JOB: build the data layer of a to-do app. Every real app keeps a list of records (dicts), changes
them, filters and sorts them, and saves them as text so they survive a restart. You write exactly that,
with the validation that stops bad data getting in.

A task is a dict:  {"id": 1, "title": "Write report", "done": False, "priority": 1, "tags": ["work"]}
Priority 1 is the most urgent, 3 the least.

Useful tools: max(..., default=0), str.strip, sorted(set(...)), list comprehensions, sorted(key=...),
json.dumps / json.loads, isinstance, round().
"""
import json

KEYS = {"id": int, "title": str, "done": bool, "priority": int, "tags": list}


def add_task(tasks, title, priority=2, tags=()):
    """Append a new task to `tasks` and return it. The id is one more than the highest id (1 for an empty
    list). The title is stripped and must not be empty, and priority must be 1, 2 or 3 (ValueError for
    both). Tags are lowercased, de-duplicated and sorted. The new task starts with done=False."""
    title = title.strip()
    if not title:
        raise ValueError("a task needs a title")
    if priority not in (1, 2, 3):
        raise ValueError("priority must be 1, 2 or 3")
    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "done": False,
        "priority": priority,
        "tags": sorted({tag.lower() for tag in tags}),
    }
    tasks.append(task)
    return task


def find(tasks, task_id):
    """The task with this id. An unknown id raises KeyError."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise KeyError(task_id)


def complete(tasks, task_id):
    """Mark a task done and return it (KeyError for an unknown id). Completing it twice is harmless."""
    task = find(tasks, task_id)
    task["done"] = True
    return task


def remove(tasks, task_id):
    """Delete a task from the list and return it (KeyError for an unknown id). Other ids do NOT change."""
    task = find(tasks, task_id)
    tasks.remove(task)
    return task


def pending(tasks, tag=None):
    """The tasks that are not done, most urgent first (priority 1 before 3, ties by id). With a tag, only
    tasks that have that tag (compare in lowercase). Return a new list; do not reorder `tasks`."""
    wanted = tag.lower() if tag else None
    chosen = [t for t in tasks if not t["done"] and (wanted is None or wanted in t["tags"])]
    return sorted(chosen, key=lambda t: (t["priority"], t["id"]))


def summary(tasks):
    """'2 of 4 done (50%)': done count, total, and the percentage rounded to a whole number (0% for an empty list)."""
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pct = round(100 * done / total) if total else 0
    return str(done) + " of " + str(total) + " done (" + str(pct) + "%)"


def render(task):
    """One line: '[x] 3. Buy milk (p2) #home #weekly' (use '[ ]' when not done). Tags come last, each with a
    '#', separated by spaces; no tags means no trailing space."""
    line = "[" + ("x" if task["done"] else " ") + "] " + str(task["id"]) + ". " + task["title"] + " (p" + str(task["priority"]) + ")"
    if task["tags"]:
        line += " " + " ".join("#" + tag for tag in task["tags"])
    return line


def save_tasks(tasks):
    """The list as JSON text, indented by 2 spaces, with keys in alphabetical order."""
    return json.dumps(tasks, indent=2, sort_keys=True)


def load_tasks(text):
    """Parse JSON text back into a list of tasks. Anything wrong raises ValueError: text that is not JSON,
    a top level that is not a list, a task that is not a dict, a missing key, or a key of the wrong type
    (note that True is an int in Python, so do not accept a bool as an id or a priority)."""
    data = json.loads(text)
    if not isinstance(data, list):
        raise ValueError("expected a list of tasks")
    for task in data:
        if not isinstance(task, dict):
            raise ValueError("each task must be an object")
        for key, kind in KEYS.items():
            if key not in task:
                raise ValueError("task is missing " + key)
            value = task[key]
            if not isinstance(value, kind) or (kind is int and isinstance(value, bool)):
                raise ValueError(key + " has the wrong type")
    return data


def sample():
    tasks = []
    add_task(tasks, "Write report", 1, ["Work"])
    add_task(tasks, "Buy milk", 2, ["home", "weekly"])
    add_task(tasks, "Call dentist", 3)
    add_task(tasks, "Fix bug", 1, ["work", "urgent", "WORK"])
    return tasks


def check_add_task():
    tasks = []
    first = add_task(tasks, "  Write report ", 1, ["Work", "work", "Home"])
    assert first == {"id": 1, "title": "Write report", "done": False, "priority": 1, "tags": ["home", "work"]}, "got " + repr(first)
    assert add_task(tasks, "Second")["id"] == 2 and add_task(tasks, "Third", 3)["priority"] == 3
    assert len(tasks) == 3 and tasks[0] is first, "tasks are appended to the list you pass in"
    assert add_task(tasks, "Default")["priority"] == 2 and add_task(tasks, "No tags")["tags"] == []


def check_add_task_validation():
    for title, priority in [("", 2), ("   ", 2), ("ok", 0), ("ok", 4), ("ok", "high")]:
        tasks = []
        try:
            add_task(tasks, title, priority)
        except ValueError:
            assert tasks == [], "a rejected task must not be added"
            continue
        raise AssertionError("add_task(" + repr(title) + ", " + repr(priority) + ") should raise ValueError")


def check_ids_never_reused():
    tasks = sample()
    remove(tasks, 4)
    assert add_task(tasks, "New")["id"] == 4, "the highest id is 3, so the next is 4"
    remove(tasks, 2)
    assert add_task(tasks, "Newer")["id"] == 5, "removing a middle task must not make ids repeat"


def check_find_complete_remove():
    tasks = sample()
    assert find(tasks, 2)["title"] == "Buy milk"
    assert complete(tasks, 2)["done"] is True and complete(tasks, 2)["done"] is True
    assert remove(tasks, 1)["title"] == "Write report" and [t["id"] for t in tasks] == [2, 3, 4]
    for action in (find, complete, remove):
        try:
            action(tasks, 99)
        except KeyError:
            continue
        raise AssertionError(action.__name__ + " with an unknown id should raise KeyError")


def check_pending():
    tasks = sample()
    assert [t["id"] for t in pending(tasks)] == [1, 4, 2, 3], "priority first, then id"
    complete(tasks, 1)
    assert [t["id"] for t in pending(tasks)] == [4, 2, 3] and [t["id"] for t in tasks] == [1, 2, 3, 4], "do not reorder the original"
    assert [t["id"] for t in pending(tasks, "WORK")] == [4], "tag filter ignores case"
    assert pending(tasks, "nothing") == [] and pending([]) == []


def check_summary():
    tasks = sample()
    assert summary(tasks) == "0 of 4 done (0%)"
    complete(tasks, 1)
    complete(tasks, 2)
    assert summary(tasks) == "2 of 4 done (50%)"
    complete(tasks, 3)
    assert summary(tasks) == "3 of 4 done (75%)"
    assert summary(tasks[:1]) == "1 of 1 done (100%)" and summary([]) == "0 of 0 done (0%)"
    assert summary(sample()[:3]) == "0 of 3 done (0%)" and summary([dict(t, done=i == 0) for i, t in enumerate(sample()[:3])]) == "1 of 3 done (33%)"
    assert summary([dict(t, done=i < 2) for i, t in enumerate(sample()[:3])]) == "2 of 3 done (67%)", "66.67 rounds UP to 67, it is not cut off"


def check_render():
    tasks = sample()
    assert render(tasks[1]) == "[ ] 2. Buy milk (p2) #home #weekly", "got " + repr(render(tasks[1]))
    assert render(tasks[2]) == "[ ] 3. Call dentist (p3)", "no tags means no trailing space"
    complete(tasks, 3)
    assert render(tasks[2]) == "[x] 3. Call dentist (p3)"


def check_save_and_load():
    tasks = sample()
    complete(tasks, 2)
    text = save_tasks(tasks)
    assert text.startswith("[\n  {\n    \"done\": false,"), "indent by 2 and sort the keys: " + text[:40]
    assert load_tasks(text) == tasks, "saving then loading must give back the same tasks"
    assert load_tasks("[]") == [] and save_tasks([]) == "[]"


def check_load_rejects_bad_data():
    good = {"id": 1, "title": "x", "done": False, "priority": 1, "tags": []}
    bad_inputs = [
        "not json",
        "{}",
        '"text"',
        "[1]",
        json.dumps([{k: v for k, v in good.items() if k != "tags"}]),
        json.dumps([dict(good, id="1")]),
        json.dumps([dict(good, done="no")]),
        json.dumps([dict(good, tags="work")]),
        json.dumps([dict(good, priority=True)]),
    ]
    for text in bad_inputs:
        try:
            load_tasks(text)
        except ValueError:
            continue
        raise AssertionError("load_tasks should raise ValueError for " + text[:50])


CHECKS = [
    ("add_task", check_add_task),
    ("add_task: validation", check_add_task_validation),
    ("ids are never reused", check_ids_never_reused),
    ("find, complete, remove", check_find_complete_remove),
    ("pending", check_pending),
    ("summary", check_summary),
    ("render", check_render),
    ("save_tasks and load_tasks", check_save_and_load),
    ("load_tasks: bad data", check_load_rejects_bad_data),
]

def run_checks(checks):
    passed = 0
    for name, check in checks:
        try:
            check()
            passed += 1
            print("  ok    " + name)
        except NotImplementedError as todo:
            print("  todo  " + name + "   -> " + str(todo))
        except AssertionError as failure:
            print("  FAIL  " + name + "   -> " + (str(failure) or "an assert failed"))
        except Exception as error:  # a bug in your code: show it, keep checking the rest
            print("  ERROR " + name + "   -> " + type(error).__name__ + ": " + str(error))
    print(str(passed) + " of " + str(len(checks)) + " checks pass")
    if passed == len(checks):
        print("OK")


if __name__ == "__main__":
    run_checks(CHECKS)
