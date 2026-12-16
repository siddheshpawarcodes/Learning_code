"""
PYTHON SOLUTIONS: Heaps and Priority Queues (all 50 practice problems)

JavaScript course, Phase 5, topic 9. The problems are in 05-data-structures/09-heaps-and-priority-queues/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (siftUpOnce -> sift_up_once). undefined -> None,
objects like { name, priority } -> dicts, arrays -> lists. Python has `heapq` (a min-heap on a list) and these
solutions build the heaps by hand on purpose; the last problems note where heapq would shorten the code.
"""
from collections import deque


# ---- The Heap kit (the Python version of the kit in "How to use this file") ------------------------------
class Heap:
    """A heap stored in a list. compare(a, b) < 0 means a belongs above b (the default makes a min-heap)."""

    def __init__(self, compare=lambda a, b: a - b):
        self.items = []
        self.compare = compare

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        return self.items[0] if self.items else None

    def push(self, value):
        self.items.append(value)
        self.sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            return None
        top = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self.sift_down(0)
        return top

    def sift_up(self, index):
        child = index
        while child > 0:
            parent = (child - 1) // 2
            if self.compare(self.items[child], self.items[parent]) >= 0:
                break
            self.swap(child, parent)
            child = parent

    def sift_down(self, index):
        parent = index
        while 2 * parent + 1 < len(self.items):
            left = 2 * parent + 1
            right = left + 1
            better = left
            if right < len(self.items) and self.compare(self.items[right], self.items[left]) < 0:
                better = right
            if self.compare(self.items[better], self.items[parent]) >= 0:
                break
            self.swap(parent, better)
            parent = better

    def swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]


# ---- 01 Children that exist ----------------------------------------------------------------------------
# Approach: the children of index i are 2i + 1 and 2i + 2; keep only the ones that are below `size`.
def child_positions(index, size):
    return [child for child in (2 * index + 1, 2 * index + 2) if child < size]


assert child_positions(1, 6) == [3, 4] and child_positions(2, 6) == [5] and child_positions(4, 6) == []


# ---- 02 Steps up to the top ----------------------------------------------------------------------------
# Approach: the parent of index i is (i - 1) // 2. Count the moves until index 0 (no logarithms).
def steps_up_to_top(index):
    steps = 0
    while index > 0:
        index = (index - 1) // 2
        steps += 1
    return steps


assert steps_up_to_top(0) == 0 and steps_up_to_top(6) == 2 and steps_up_to_top(7) == 3


# ---- 03 Draw the tree rows ---------------------------------------------------------------------------
# Approach: row 0 holds 1 item, and each row can hold twice as many as the row above. Slice the list row by row;
# the last row may be shorter. Slices are new lists, so the input is not changed.
def split_into_rows(items):
    rows = []
    start = 0
    width = 1
    while start < len(items):
        rows.append(items[start:start + width])
        start += width
        width *= 2
    return rows


assert split_into_rows([2, 5, 3, 9, 6, 8]) == [[2], [5, 3], [9, 6, 8]] and split_into_rows([7]) == [[7]] and split_into_rows([]) == []


# ---- 04 Where heapify starts ---------------------------------------------------------------------------
# Approach: the last item is at index size - 1, and its parent is (size - 2) // 2: the last item that has a child.
def last_parent_index(size):
    if size < 2:
        return -1
    return (size - 2) // 2


assert last_parent_index(6) == 2 and last_parent_index(8) == 3 and last_parent_index(1) == -1 and last_parent_index(0) == -1


# ---- 05 Is it a min-heap --------------------------------------------------------------------------------
# Approach: every item (except the root) must be at least as large as its parent. Equal values are fine.
def is_min_heap_array(items):
    return all(items[i] >= items[(i - 1) // 2] for i in range(1, len(items)))


assert is_min_heap_array([1, 3, 2, 7, 4]) is True and is_min_heap_array([1, 3, 2, 7, 2]) is False
assert is_min_heap_array([]) is True and is_min_heap_array([5]) is True and is_min_heap_array([2, 2, 2]) is True


# ---- 06 Peek without removing ----------------------------------------------------------------------------
# Approach: the smallest item is at index 0. Test for "empty" with the length, not with the value (0 is valid).
class TinyMinHeap:
    def __init__(self, items):
        self.items = items

    def peek(self):
        return self.items[0] if len(self.items) > 0 else None

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0


tiny = TinyMinHeap([2, 5, 3])
assert (tiny.peek(), tiny.size(), tiny.is_empty()) == (2, 3, False)
assert (TinyMinHeap([]).peek(), TinyMinHeap([]).size(), TinyMinHeap([]).is_empty()) == (None, 0, True) and TinyMinHeap([0]).peek() == 0


# ---- 07 Pop everything in order ---------------------------------------------------------------------------
# Approach: push every number, then pop until empty: each pop returns the smallest left, so they come out sorted
# (this is heap sort's idea, without touching the input).
def drain_in_order(numbers):
    heap = Heap()
    for number in numbers:
        heap.push(number)
    result = []
    while not heap.is_empty():
        result.append(heap.pop())
    return result


assert drain_in_order([5, 1, 4]) == [1, 4, 5] and drain_in_order([2, 2, 1]) == [1, 2, 2] and drain_in_order([]) == []


# ---- 08 Largest three ---------------------------------------------------------------------------------
# Approach: a MAX-heap (compare b - a) puts the largest on top; pop up to three times.
def largest_three(numbers):
    heap = Heap(lambda a, b: b - a)
    for number in numbers:
        heap.push(number)
    return [heap.pop() for _ in range(min(3, heap.size()))]


assert largest_three([4, 9, 1, 7, 3]) == [9, 7, 4] and largest_three([5, 5, 2]) == [5, 5, 2] and largest_three([8, 2]) == [8, 2]
assert largest_three([]) == []


# ---- 09 Run a heap script -----------------------------------------------------------------------------
# Approach: run each command on a new min-heap; pop, peek and size each produce one answer (None for an empty heap).
def run_script(commands):
    heap = Heap()
    answers = []
    for command in commands:
        if command[0] == "push":
            heap.push(command[1])
        elif command[0] == "pop":
            answers.append(heap.pop())
        elif command[0] == "peek":
            answers.append(heap.peek())
        else:
            answers.append(heap.size())
    return answers


assert run_script([["push", 5], ["push", 2], ["peek"], ["pop"], ["pop"], ["pop"], ["size"]]) == [2, 2, 5, None, 0]
assert run_script([]) == []


# ---- 10 Pop until the limit -----------------------------------------------------------------------------
# Approach: while the top is below the limit, pop and count it. The first top that is NOT below the limit means
# everything left is at least that large, so stop.
def count_below_limit(numbers, limit):
    heap = Heap()
    for number in numbers:
        heap.push(number)
    count = 0
    while not heap.is_empty() and heap.peek() < limit:
        heap.pop()
        count += 1
    return count


assert count_below_limit([5, 1, 9, 3], 4) == 2 and count_below_limit([4, 4], 4) == 0 and count_below_limit([], 3) == 0


# ---- 11 Sift up once -----------------------------------------------------------------------------------
# Approach: one step of sift up. At the top, or not smaller than the parent: nothing to do. Otherwise swap with the
# parent and report the parent's index so the caller can continue.
def sift_up_once(items, index):
    if index == 0:
        return index
    parent = (index - 1) // 2
    if items[index] >= items[parent]:
        return index
    items[index], items[parent] = items[parent], items[index]
    return parent


data = [3, 5, 4, 2]
assert sift_up_once(data, 3) == 1 and data == [3, 2, 4, 5]
assert sift_up_once(data, 1) == 0 and data == [2, 3, 4, 5]
assert sift_up_once(data, 0) == 0 and data == [2, 3, 4, 5]


# ---- 12 Push into an array heap --------------------------------------------------------------------------
# Approach: put the value at the end, then keep swapping it with its parent while it is smaller.
def push_min(items, value):
    items.append(value)
    index = len(items) - 1
    while True:
        moved = sift_up_once(items, index)
        if moved == index:
            break
        index = moved


data = [3, 5, 4]
push_min(data, 2)
assert data == [2, 3, 4, 5]
data = []
push_min(data, 7)
assert data == [7]
data = [1, 2, 3]
push_min(data, 9)
assert data == [1, 2, 3, 9]


# ---- 13 Count the swaps of a push ----------------------------------------------------------------------
# Approach: simulate the push on a COPY and count the swaps (each swap is one level climbed).
def count_push_swaps(heap_items, value):
    items = list(heap_items)
    items.append(value)
    index = len(items) - 1
    swaps = 0
    while index > 0:
        parent = (index - 1) // 2
        if items[index] >= items[parent]:
            break
        items[index], items[parent] = items[parent], items[index]
        index = parent
        swaps += 1
    return swaps


original = [3, 5, 4, 9, 6, 8]
assert count_push_swaps(original, 2) == 2 and original == [3, 5, 4, 9, 6, 8]
assert count_push_swaps([3, 5, 4], 10) == 0 and count_push_swaps([5, 6, 7, 8, 9, 10, 11], 1) == 3


# ---- 14 Smaller child position --------------------------------------------------------------------------
# Approach: sift down must swap with the SMALLER child. Left child 2i + 1 (none: no children), right child 2i + 2
# (only counts if it exists and is strictly smaller, so a tie goes to the left).
def smaller_child_index(items, index):
    left = 2 * index + 1
    if left >= len(items):
        return -1
    right = left + 1
    if right < len(items) and items[right] < items[left]:
        return right
    return left


assert smaller_child_index([2, 7, 4, 9, 8], 0) == 2 and smaller_child_index([2, 4, 4], 0) == 1
assert smaller_child_index([2, 7, 4, 9, 8], 2) == -1 and smaller_child_index([1, 3], 0) == 1


# ---- 15 Sift down once ------------------------------------------------------------------------------
# Approach: find the smaller child; with none, or when the item is not larger than it, nothing to do. Otherwise
# swap and report the child's index.
def sift_down_once(items, index):
    child = smaller_child_index(items, index)
    if child == -1 or items[index] <= items[child]:
        return index
    items[index], items[child] = items[child], items[index]
    return child


data = [9, 3, 2, 5]
assert sift_down_once(data, 0) == 2 and data == [2, 3, 9, 5]
assert sift_down_once(data, 2) == 2 and data == [2, 3, 9, 5]
data = [5, 3]
assert sift_down_once(data, 0) == 1 and data == [3, 5]


# ---- 16 Pop from an array heap ---------------------------------------------------------------------------
# Approach: save the root, remove the LAST item, put it at the root if any items remain, then sift it down by
# swapping with its smaller child until it is not larger than its children.
def pop_min(items):
    if not items:
        return None
    top = items[0]
    last = items.pop()
    if items:
        items[0] = last
        index = 0
        while True:
            moved = sift_down_once(items, index)
            if moved == index:
                break
            index = moved
    return top


data = [1, 3, 2, 5]
assert pop_min(data) == 1 and data == [2, 3, 5]
data = [4]
assert pop_min(data) == 4 and data == [] and pop_min([]) is None


# ---- 17 Build a heap by pushing --------------------------------------------------------------------------
# Approach: start from an empty list and push the numbers one at a time, in the given order. The result depends on
# the order of the pushes, and many arrays are valid heaps of the same numbers.
def build_by_pushing(numbers):
    items = []
    for number in numbers:
        push_min(items, number)
    return items


assert build_by_pushing([5, 3, 8, 1]) == [1, 3, 8, 5] and build_by_pushing([7, 6, 5, 4, 3]) == [3, 4, 6, 7, 5]
assert build_by_pushing([1, 2, 3, 4]) == [1, 2, 3, 4] and build_by_pushing([]) == []


# ---- 18 Replace the top ------------------------------------------------------------------------------
# Approach: return the smallest and insert a new value in ONE step: write the value at the root and sift it down.
# One sift instead of a pop plus a push (the tool behind top-k problems).
def replace_top(items, value):
    if not items:
        items.append(value)
        return None
    top = items[0]
    items[0] = value
    index = 0
    while True:
        moved = sift_down_once(items, index)
        if moved == index:
            break
        index = moved
    return top


data = [1, 3, 2, 5]
assert replace_top(data, 4) == 1 and data == [2, 3, 4, 5]
data = [2, 3]
assert replace_top(data, 1) == 2 and data == [1, 3]
data = []
assert replace_top(data, 9) is None and data == [9]


# ---- 19 Fix the lazy sift down ------------------------------------------------------------------------
# Approach: the bug was looking only at the LEFT child. When the right child is smaller, the item must swap with
# THAT one. Use the smaller child every time (smaller_child_index of problem 14).
def sift_down_full(items, index):
    while True:
        child = smaller_child_index(items, index)
        if child == -1 or items[index] <= items[child]:
            return
        items[index], items[child] = items[child], items[index]
        index = child


data = [4, 6, 2]
sift_down_full(data, 0)
assert data == [2, 6, 4]
data = [10, 4, 6, 5, 7, 8, 9]
sift_down_full(data, 0)
assert data == [4, 5, 6, 10, 7, 8, 9]
data = [5, 3]
sift_down_full(data, 0)
assert data == [3, 5]


# ---- 20 How many levels deep -------------------------------------------------------------------------
# Approach: level 1 holds 1 slot, level 2 holds 2, level 3 holds 4... Add levels until the slots cover `size`.
def count_levels(size):
    levels = 0
    slots = 0
    row = 1
    while slots < size:
        slots += row
        row *= 2
        levels += 1
    return levels


assert count_levels(1) == 1 and count_levels(6) == 3 and count_levels(1000000) == 20 and count_levels(0) == 0 and count_levels(7) == 3
assert count_levels(8) == 4


# ---- 21 Build a MinHeap class -------------------------------------------------------------------------
# Approach: push adds at the end and sifts up; pop saves the root, moves the LAST item to the root and sifts down.
class MinHeap:
    def __init__(self):
        self.items = []

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        return self.items[0] if self.items else None

    def push(self, value):
        self.items.append(value)
        self.sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            return None
        top = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self.sift_down(0)
        return top

    def sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index] >= self.items[parent]:
                break
            self.items[index], self.items[parent] = self.items[parent], self.items[index]
            index = parent

    def sift_down(self, index):
        while True:
            smaller = smaller_child_index(self.items, index)
            if smaller == -1 or self.items[index] <= self.items[smaller]:
                break
            self.items[index], self.items[smaller] = self.items[smaller], self.items[index]
            index = smaller


heap = MinHeap()
for value in (6, 2, 9, 4, 7, 1, 8):
    heap.push(value)
assert heap.items == [1, 4, 2, 6, 7, 9, 8] and heap.peek() == 1 and heap.size() == 7 and heap.is_empty() is False
assert heap.pop() == 1 and heap.items == [2, 4, 8, 6, 7, 9] and MinHeap().pop() is None and MinHeap().peek() is None


# ---- 22 Plug in a comparator ------------------------------------------------------------------------------
# Approach: replace every hard-wired "<" / ">=" with the comparator: compare(a, b) < 0 means a belongs ABOVE b.
# Then one class is a min-heap, a max-heap, or a heap of objects.
class FlexibleHeap:
    def __init__(self, compare):
        self.items = []
        self.compare = compare

    def size(self):
        return len(self.items)

    def peek(self):
        return self.items[0] if self.items else None

    def push(self, value):
        self.items.append(value)
        index = len(self.items) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self.compare(self.items[index], self.items[parent]) >= 0:
                break
            self.items[index], self.items[parent] = self.items[parent], self.items[index]
            index = parent

    def pop(self):
        if not self.items:
            return None
        top = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            index = 0
            while 2 * index + 1 < len(self.items):
                left = 2 * index + 1
                better = left
                if left + 1 < len(self.items) and self.compare(self.items[left + 1], self.items[left]) < 0:
                    better = left + 1
                if self.compare(self.items[better], self.items[index]) >= 0:
                    break
                self.items[index], self.items[better] = self.items[better], self.items[index]
                index = better
        return top


max_heap = FlexibleHeap(lambda a, b: b - a)
for value in (3, 8, 5, 10):
    max_heap.push(value)
assert max_heap.items == [10, 8, 5, 3] and max_heap.pop() == 10 and max_heap.size() == 3 and max_heap.peek() == 8
by_length = FlexibleHeap(lambda a, b: len(a) - len(b))
for word in ("pear", "fig", "banana"):
    by_length.push(word)
assert by_length.pop() == "fig" and FlexibleHeap(lambda a, b: a - b).pop() is None


# ---- 23 Max heap from a min heap -------------------------------------------------------------------------
# Approach: store every number NEGATED in a min-heap (the largest number becomes the smallest stored value) and
# negate again when reading.
class MaxHeapByNegation:
    def __init__(self):
        self.heap = Heap()

    def push(self, value):
        self.heap.push(-value)

    def pop(self):
        stored = self.heap.pop()
        return None if stored is None else -stored

    def peek(self):
        stored = self.heap.peek()
        return None if stored is None else -stored

    def size(self):
        return self.heap.size()


negated = MaxHeapByNegation()
for value in (3, 9, 1):
    negated.push(value)
assert negated.peek() == 9 and [negated.pop() for _ in range(4)] == [9, 3, 1, None] and MaxHeapByNegation().peek() is None
zero = MaxHeapByNegation()
zero.push(0)
assert zero.peek() == 0 and zero.pop() == 0 and zero.size() == 0


# ---- 24 Order tasks by priority -------------------------------------------------------------------------
# Approach: a heap whose comparator looks at the priority number (lower = more urgent); pop them all.
def order_tasks_by_priority(tasks):
    heap = Heap(lambda a, b: a["priority"] - b["priority"])
    for task in tasks:
        heap.push(task)
    return [heap.pop()["name"] for _ in range(heap.size())]


assert order_tasks_by_priority([
    {"name": "email", "priority": 3},
    {"name": "deploy", "priority": 1},
    {"name": "lunch", "priority": 2},
]) == ["deploy", "lunch", "email"] and order_tasks_by_priority([]) == []


# ---- 25 First come first served among equals -------------------------------------------------------------
# Approach: a heap alone does not keep equal priorities in arrival order. Give every entry its arrival NUMBER and let
# the comparator break priority ties with it.
def order_with_arrival(tasks):
    heap = Heap(lambda a, b: (a["priority"] - b["priority"]) or (a["arrival"] - b["arrival"]))
    for arrival, task in enumerate(tasks):
        heap.push({"name": task["name"], "priority": task["priority"], "arrival": arrival})
    return [heap.pop()["name"] for _ in range(heap.size())]


assert order_with_arrival([
    {"name": "a", "priority": 2}, {"name": "b", "priority": 1},
    {"name": "c", "priority": 2}, {"name": "d", "priority": 1},
]) == ["b", "d", "a", "c"]
assert order_with_arrival([{"name": "x", "priority": 5}, {"name": "y", "priority": 5}]) == ["x", "y"]


# ---- 26 Build a PriorityQueue class ---------------------------------------------------------------------
# Approach: a heap of entries {item, priority, arrival}. The comparator puts the HIGHER priority number on top, and
# for equal priorities the SMALLER arrival number (first come, first served). Callers only ever see items.
class PriorityQueue:
    def __init__(self):
        self.heap = Heap(lambda a, b: (b["priority"] - a["priority"]) or (a["arrival"] - b["arrival"]))
        self.arrivals = 0

    def enqueue(self, item, priority):
        self.heap.push({"item": item, "priority": priority, "arrival": self.arrivals})
        self.arrivals += 1

    def dequeue(self):
        entry = self.heap.pop()
        return None if entry is None else entry["item"]

    def peek(self):
        entry = self.heap.peek()
        return None if entry is None else entry["item"]

    def size(self):
        return self.heap.size()

    def is_empty(self):
        return self.heap.is_empty()


queue = PriorityQueue()
for item, priority in (("write report", 2), ("fix outage", 9), ("lunch", 2), ("call mom", 5)):
    queue.enqueue(item, priority)
assert queue.peek() == "fix outage" and queue.size() == 4
assert [queue.dequeue() for _ in range(4)] == ["fix outage", "call mom", "write report", "lunch"]
assert PriorityQueue().dequeue() is None and PriorityQueue().peek() is None and queue.is_empty()


# ---- 27 Alphabetical waiting list --------------------------------------------------------------------------
# Approach: text cannot be subtracted, so the comparator returns -1, 0 or 1 by comparing the lower-case forms
# (True - False is 1). The names themselves are stored exactly as written.
def alphabetical_names(names):
    def compare_text(a, b):
        low_a, low_b = a.lower(), b.lower()
        return (low_a > low_b) - (low_a < low_b)

    heap = Heap(compare_text)
    for name in names:
        heap.push(name)
    return [heap.pop() for _ in range(heap.size())]


assert alphabetical_names(["bob", "Alice", "carol"]) == ["Alice", "bob", "carol"]
assert alphabetical_names(["Zed", "amy", "Bea"]) == ["amy", "Bea", "Zed"] and alphabetical_names([]) == []


# ---- 28 Serve one per round -----------------------------------------------------------------------------
# Approach: one heap of waiting requests. Each round: push the arrivals first, then serve ONE (the most urgent one
# waiting at that moment, maybe from an earlier round). After the last round keep serving until the heap is empty.
def serve_one_per_round(rounds):
    heap = Heap(lambda a, b: a["priority"] - b["priority"])
    served = []
    for arrivals in rounds:
        for request in arrivals:
            heap.push(request)
        if not heap.is_empty():
            served.append(heap.pop()["name"])
    while not heap.is_empty():
        served.append(heap.pop()["name"])
    return served


assert serve_one_per_round([[{"name": "A", "priority": 3}, {"name": "B", "priority": 2}], [{"name": "C", "priority": 1}], []]) == ["B", "C", "A"]
assert serve_one_per_round([]) == [] and serve_one_per_round([[], [{"name": "Z", "priority": 1}]]) == ["Z"]


# ---- 29 Searching a heap is slow -------------------------------------------------------------------------
# Approach: scan from index 0. An item larger than the target can have nothing useful below it (everything below is
# at least as large), so prune: skip any index whose parent was pruned. Count every item actually looked at.
def search_min_heap(items, target):
    pruned = [False] * len(items)
    inspected = 0
    for index in range(len(items)):
        if index > 0 and pruned[(index - 1) // 2]:
            pruned[index] = True
            continue
        inspected += 1
        if items[index] == target:
            return {"found": True, "inspected": inspected}
        if items[index] > target:
            pruned[index] = True
    return {"found": False, "inspected": inspected}


assert search_min_heap([1, 3, 2, 7, 4, 5, 6], 4) == {"found": True, "inspected": 5}
assert search_min_heap([1, 3, 2, 7, 4, 5, 6], 0) == {"found": False, "inspected": 1}
assert search_min_heap([1, 3, 2, 7, 4, 5, 6], 10) == {"found": False, "inspected": 7} and search_min_heap([], 1) == {"found": False, "inspected": 0}


# ---- 30 The largest hides in a leaf ----------------------------------------------------------------------
# Approach: the largest item of a min-heap cannot have a bigger item below it, so it is a leaf. The leaves are the
# last indexes, starting at size // 2. Scan only those.
def largest_in_min_heap(items):
    leaves = items[len(items) // 2:]
    if not leaves:
        return {"largest": None, "checked": 0}
    return {"largest": max(leaves), "checked": len(leaves)}


assert largest_in_min_heap([1, 3, 2, 7, 4, 5, 6]) == {"largest": 7, "checked": 4}
assert largest_in_min_heap([5]) == {"largest": 5, "checked": 1} and largest_in_min_heap([]) == {"largest": None, "checked": 0}


# ---- 31 Heapify in place -----------------------------------------------------------------------------
# Approach: leaves are already one-item heaps. Starting at the last parent (size // 2 - 1) and moving back to index
# 0, sift each item down. O(n), faster than n pushes at O(n log n). (Python's heapq.heapify does the same.)
def heapify_min(items):
    for index in range(len(items) // 2 - 1, -1, -1):
        sift_down_full(items, index)
    return items


assert heapify_min([8, 5, 6, 2, 1, 7]) == [1, 2, 6, 8, 5, 7] and heapify_min([5, 4, 3, 2, 1]) == [1, 2, 3, 5, 4] and heapify_min([]) == []


# ---- 32 Heapify vs many pushes ----------------------------------------------------------------------------
# Approach: count the swaps both ways. Pushing: append, then swap up while smaller than the parent. Heapify: sift
# down every parent from the last one to 0. Heapify does fewer swaps.
def compare_build_costs(numbers):
    pushed = []
    push_swaps = 0
    for number in numbers:
        pushed.append(number)
        index = len(pushed) - 1
        while index > 0 and pushed[index] < pushed[(index - 1) // 2]:
            parent = (index - 1) // 2
            pushed[index], pushed[parent] = pushed[parent], pushed[index]
            index = parent
            push_swaps += 1
    heapified = list(numbers)
    heapify_swaps = 0
    for start in range(len(heapified) // 2 - 1, -1, -1):
        index = start
        while True:
            child = smaller_child_index(heapified, index)
            if child == -1 or heapified[index] <= heapified[child]:
                break
            heapified[index], heapified[child] = heapified[child], heapified[index]
            index = child
            heapify_swaps += 1
    return {"pushSwaps": push_swaps, "heapifySwaps": heapify_swaps}


assert compare_build_costs([5, 4, 3, 2, 1]) == {"pushSwaps": 6, "heapifySwaps": 3}
assert compare_build_costs([9, 8, 7, 6, 5, 4, 3, 2, 1]) == {"pushSwaps": 16, "heapifySwaps": 7}
assert compare_build_costs([1, 2, 3, 4, 5]) == {"pushSwaps": 0, "heapifySwaps": 0} and compare_build_costs([]) == {"pushSwaps": 0, "heapifySwaps": 0}


# ---- 33 In-place heap sort -----------------------------------------------------------------------------
# Approach: (1) heapify into a MAX-heap inside the array. (2) for end from the last index down to 1: swap the top (the
# largest) with items[end], which puts it in its final slot, then sift the new root down, treating only the first
# `end` slots as the heap.
def sift_down_max(items, index, size):
    while 2 * index + 1 < size:
        child = 2 * index + 1
        if child + 1 < size and items[child + 1] > items[child]:
            child += 1
        if items[child] <= items[index]:
            break
        items[index], items[child] = items[child], items[index]
        index = child


def heap_sort_ascending(items):
    for index in range(len(items) // 2 - 1, -1, -1):
        sift_down_max(items, index, len(items))
    for end in range(len(items) - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        sift_down_max(items, 0, end)
    return items


assert heap_sort_ascending([6, 2, 9, 4, 7]) == [2, 4, 6, 7, 9] and heap_sort_ascending([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]
assert heap_sort_ascending([]) == [] and heap_sort_ascending([1]) == [1]


# ---- 34 Heap sort by a key --------------------------------------------------------------------------
# Approach: the same heap sort, but "bigger" is decided by the comparator: compare(a, b) < 0 means a comes BEFORE b,
# so the heap keeps the item that comes LAST on top (a child belongs above its parent when compare(child, parent)
# is greater than 0). Heap sort is not stable: equal keys may swap places.
def heap_sort_records(records, compare):
    def sift_down(index, size):
        while 2 * index + 1 < size:
            child = 2 * index + 1
            if child + 1 < size and compare(records[child + 1], records[child]) > 0:
                child += 1
            if compare(records[child], records[index]) <= 0:
                break
            records[index], records[child] = records[child], records[index]
            index = child

    for index in range(len(records) // 2 - 1, -1, -1):
        sift_down(index, len(records))
    for end in range(len(records) - 1, 0, -1):
        records[0], records[end] = records[end], records[0]
        sift_down(0, end)
    return records


people = [{"name": "Cy", "age": 30}, {"name": "Al", "age": 25}, {"name": "Bo", "age": 35}]
assert [p["name"] for p in heap_sort_records(people, lambda a, b: a["age"] - b["age"])] == ["Al", "Cy", "Bo"]
assert heap_sort_records([], lambda a, b: a["age"] - b["age"]) == []
assert [p["name"] for p in heap_sort_records(people, lambda a, b: b["age"] - a["age"])] == ["Bo", "Cy", "Al"]


# ---- 35 Merge two heaps --------------------------------------------------------------------------------
# Approach: join the two arrays into a NEW list and heapify it from the bottom: O(n + m), instead of popping one heap
# into the other (O(m log(n + m))). The inputs are not changed.
def merge_heap_arrays(first_heap, second_heap):
    return heapify_min(first_heap + second_heap)  # `+` makes a new list


one, two = [1, 3, 2], [0, 5, 4]
assert merge_heap_arrays(one, two) == [0, 1, 2, 3, 5, 4] and one == [1, 3, 2] and two == [0, 5, 4]
assert merge_heap_arrays([], [1, 2]) == [1, 2] and merge_heap_arrays([2], [1]) == [1, 2] and merge_heap_arrays([], []) == []


# ---- 36 Kth largest with a small heap -------------------------------------------------------------------
# Approach: keep a MIN-heap of the k largest numbers seen so far. While it holds fewer than k, push. After that a
# new number matters only if it beats the top (the smallest of the k): replace the top. At the end the top is the
# k-th largest. Track the biggest size the heap ever had to show that it never passed k.
def kth_largest_with_peak(numbers, k):
    heap = Heap()
    peak = 0
    for number in numbers:
        if heap.size() < k:
            heap.push(number)
        elif number > heap.peek():
            heap.pop()
            heap.push(number)
        peak = max(peak, heap.size())
    return {"value": heap.peek(), "peakSize": peak}


assert kth_largest_with_peak([3, 2, 1, 5, 6, 4], 2) == {"value": 5, "peakSize": 2}
assert kth_largest_with_peak([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == {"value": 4, "peakSize": 4}
assert kth_largest_with_peak([7], 1) == {"value": 7, "peakSize": 1}


# ---- 37 Closest points to the origin -------------------------------------------------------------------
# Approach: compare SQUARED distances (same order, no square roots). A MAX-heap of size k with the farthest point on
# top: pop the top whenever it holds more than k. At the end pop everything (farthest first) and reverse.
def k_closest_points(points, k):
    def squared(point):
        return point[0] * point[0] + point[1] * point[1]

    heap = Heap(lambda a, b: squared(b) - squared(a))
    for point in points:
        heap.push(point)
        if heap.size() > k:
            heap.pop()
    result = [heap.pop() for _ in range(heap.size())]
    result.reverse()
    return result


assert k_closest_points([[1, 3], [-2, 2], [5, 8], [0, 1]], 2) == [[0, 1], [-2, 2]]
assert k_closest_points([[3, 3], [1, 1]], 5) == [[1, 1], [3, 3]] and k_closest_points([], 3) == []


# ---- 38 Kth largest in a stream ----------------------------------------------------------------------
# Approach: keep ONLY the k largest numbers in a min-heap, so each add costs O(log k). The top is the k-th largest
# once k numbers have been seen; before that there is no answer.
class KthLargestTracker:
    def __init__(self, k, initial_numbers):
        self.k = k
        self.heap = Heap()
        for number in initial_numbers:
            self.add(number)

    def add(self, value):
        if self.heap.size() < self.k:
            self.heap.push(value)
        elif value > self.heap.peek():
            self.heap.pop()
            self.heap.push(value)
        return self.heap.peek() if self.heap.size() == self.k else None


tracker = KthLargestTracker(3, [4, 5, 8, 2])
assert [tracker.add(v) for v in (3, 5, 10, 9, 4)] == [4, 5, 5, 8, 8]
assert KthLargestTracker(3, [1]).add(2) is None and KthLargestTracker(1, []).add(7) == 7


# ---- 39 Smash the heaviest stones ----------------------------------------------------------------------
# Approach: a max-heap. Take the two heaviest; if they differ, put the difference back. Stop with at most one
# stone left.
def last_stone_weight(stones):
    heap = Heap(lambda a, b: b - a)
    for stone in stones:
        heap.push(stone)
    while heap.size() > 1:
        heaviest = heap.pop()
        second = heap.pop()
        if heaviest != second:
            heap.push(heaviest - second)
    return 0 if heap.is_empty() else heap.peek()


assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1 and last_stone_weight([3, 3]) == 0 and last_stone_weight([]) == 0
assert last_stone_weight([5]) == 5


# ---- 40 Sort an almost sorted array -----------------------------------------------------------------------
# Approach: the smallest of any k + 1 consecutive numbers must be the next number of the sorted answer (it cannot
# belong more than k places later). Keep a min-heap of the most recent numbers: once it holds more than k, pop the
# smallest into the result; at the end pop everything left. O(n log k).
def sort_almost_sorted(numbers, k):
    heap = Heap()
    result = []
    for number in numbers:
        heap.push(number)
        if heap.size() > k:
            result.append(heap.pop())
    while not heap.is_empty():
        result.append(heap.pop())
    return result


assert sort_almost_sorted([6, 5, 3, 2, 8, 10, 9], 3) == [2, 3, 5, 6, 8, 9, 10] and sort_almost_sorted([2, 1], 1) == [1, 2]
assert sort_almost_sorted([1, 2, 3], 0) == [1, 2, 3] and sort_almost_sorted([], 2) == []


# ---- 41 Merge sorted log files ---------------------------------------------------------------------------
# Approach: one CANDIDATE per server in a min-heap. Pop the earliest entry, then push the next entry of the same
# server. On equal times the lower-numbered server comes first.
def merge_logs(servers):
    heap = Heap(lambda a, b: (a["time"] - b["time"]) or (a["server"] - b["server"]))
    for server, log in enumerate(servers):
        if log:
            heap.push({"time": log[0]["time"], "server": server, "index": 0, "message": log[0]["message"]})
    merged = []
    while not heap.is_empty():
        entry = heap.pop()
        merged.append(entry["message"])
        following = entry["index"] + 1
        log = servers[entry["server"]]
        if following < len(log):
            heap.push({"time": log[following]["time"], "server": entry["server"], "index": following, "message": log[following]["message"]})
    return merged


assert merge_logs([
    [{"time": 1, "message": "a1"}, {"time": 5, "message": "a2"}],
    [{"time": 1, "message": "b1"}, {"time": 3, "message": "b2"}],
    [],
]) == ["a1", "b1", "b2", "a2"] and merge_logs([]) == [] and merge_logs([[], []]) == []


# ---- 42 K smallest pair sums -------------------------------------------------------------------------------
# Approach: the smallest sum is first[0] + second[0]; after taking pair (i, j), the next candidate in that row is
# (i, j + 1). Seed the heap with (i, 0) for the first k rows only (a later row cannot beat them), then pop and push
# the next pair of the same row.
def k_smallest_pair_sums(first, second, k):
    if not first or not second:
        return []
    heap = Heap(lambda a, b: a["sum"] - b["sum"])
    for row in range(min(k, len(first))):
        heap.push({"sum": first[row] + second[0], "row": row, "column": 0})
    sums = []
    while len(sums) < k and not heap.is_empty():
        entry = heap.pop()
        sums.append(entry["sum"])
        column = entry["column"] + 1
        if column < len(second):
            heap.push({"sum": first[entry["row"]] + second[column], "row": entry["row"], "column": column})
    return sums


assert k_smallest_pair_sums([1, 7, 11], [2, 4, 6], 3) == [3, 5, 7] and k_smallest_pair_sums([1, 1, 2], [1, 2, 3], 3) == [2, 2, 3]
assert k_smallest_pair_sums([1, 2], [3], 5) == [4, 5] and k_smallest_pair_sums([], [1], 2) == []


# ---- 43 Running median with two heaps ----------------------------------------------------------------------
# Approach: the SMALLER half lives in a max-heap `lower`, the LARGER half in a min-heap `upper`, so every number in
# lower is at most every number in upper, and lower has the same size as upper or one more. The median is lower's
# top (odd count) or the average of both tops (even count).
def running_medians(numbers):
    lower = Heap(lambda a, b: b - a)  # max-heap
    upper = Heap()  # min-heap
    medians = []
    for number in numbers:
        if lower.is_empty() or number <= lower.peek():
            lower.push(number)
        else:
            upper.push(number)
        if lower.size() > upper.size() + 1:
            upper.push(lower.pop())
        elif upper.size() > lower.size():
            lower.push(upper.pop())
        if lower.size() > upper.size():
            medians.append(lower.peek())
        else:
            medians.append((lower.peek() + upper.peek()) / 2)
    return medians


assert running_medians([2, 8, 4, 10, 6, 1]) == [2, 5, 4, 6, 6, 5] and running_medians([-1, -3]) == [-1, -2] and running_medians([]) == []


# ---- 44 Cancel a waiting task ------------------------------------------------------------------------------
# Approach: a heap cannot remove an item from the middle cheaply, so cancel does NOT touch the heap: it forgets the
# task in a dict id -> current TICKET. A stale entry stays in the heap until it reaches the top, where next()
# discards it. A task added again after a cancel gets a NEW ticket, so its old entry is not mistaken for it.
class TaskScheduler:
    def __init__(self):
        self.heap = Heap(lambda a, b: a["priority"] - b["priority"])
        self.tickets = {}  # id -> ticket of the live entry
        self.last_ticket = 0

    def add(self, id, priority):
        self.last_ticket += 1
        self.tickets[id] = self.last_ticket
        self.heap.push({"id": id, "priority": priority, "ticket": self.last_ticket})

    def cancel(self, id):
        if id in self.tickets:
            del self.tickets[id]
            return True
        return False

    def next(self):
        while not self.heap.is_empty():
            entry = self.heap.pop()
            if self.tickets.get(entry["id"]) == entry["ticket"]:  # live, not a cancelled leftover
                del self.tickets[entry["id"]]
                return entry["id"]
        return None


scheduler = TaskScheduler()
scheduler.add("a", 3)
scheduler.add("b", 1)
scheduler.add("c", 2)
assert [scheduler.cancel("b"), scheduler.next(), scheduler.next(), scheduler.next(), scheduler.cancel("a")] == [True, "c", "a", None, False]
scheduler.add("x", 1)
scheduler.cancel("x")
scheduler.add("x", 5)
scheduler.add("y", 2)
assert [scheduler.next(), scheduler.next()] == ["y", "x"] and scheduler.next() is None


# ---- 45 Cooldown between repeats ----------------------------------------------------------------------
# Approach: count the letters. At every time unit run the letter with the MOST runs left that is not cooling down:
# ready counts live in a max-heap; a letter just run waits in a queue (oldest first) until time + cooldown, then goes
# back into the heap. When nothing is ready the processor idles but the clock still runs.
def minimum_time_with_cooldown(tasks, cooldown):
    counts = {}
    for task in tasks:
        counts[task] = counts.get(task, 0) + 1
    ready = Heap(lambda a, b: b - a)
    for count in counts.values():
        ready.push(count)
    cooling = deque()  # (time it becomes ready, runs left)
    time = 0
    while not ready.is_empty() or cooling:
        time += 1
        if not ready.is_empty():
            left = ready.pop() - 1
            if left > 0:
                cooling.append((time + cooldown, left))
        if cooling and cooling[0][0] == time:
            ready.push(cooling.popleft()[1])
    return time


assert minimum_time_with_cooldown(list("AAABBB"), 2) == 8 and minimum_time_with_cooldown(list("AAABBB"), 0) == 6
assert minimum_time_with_cooldown(list("AAAAB"), 2) == 10 and minimum_time_with_cooldown([], 3) == 0 and minimum_time_with_cooldown(["A"], 5) == 1


# ---- 46 Most frequent words with a heap ----------------------------------------------------------------------
# Approach: count the words with a dict, then keep a min-heap of at most k entries whose TOP is the weakest kept
# word: the lowest count, and among equal counts the alphabetically LATER word (it ranks lower). Pop the top when the
# heap holds more than k; at the end pop everything (weakest first) and reverse.
def top_frequent_words(words, k):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    def weaker_first(a, b):
        if a["count"] != b["count"]:
            return a["count"] - b["count"]
        return (b["word"] > a["word"]) - (b["word"] < a["word"])  # later word = weaker = nearer the top

    heap = Heap(weaker_first)
    for word, count in counts.items():
        heap.push({"word": word, "count": count})
        if heap.size() > k:
            heap.pop()
    best_first = [heap.pop()["word"] for _ in range(heap.size())]
    best_first.reverse()
    return best_first


assert top_frequent_words(["i", "love", "code", "i", "love", "leetcode"], 2) == ["i", "love"]
assert top_frequent_words(["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 2) == ["the", "is"]
assert top_frequent_words(["b", "a"], 1) == ["a"]


# ---- 47 Reorganize a string ------------------------------------------------------------------------------
# Approach: a max-heap of {char, count} (most letters left on top). Pop the top letter, add it to the result, reduce
# its count, and HOLD IT BACK: it goes into the heap only after the next letter has been chosen, so it can never be
# used twice in a row. Something still held back at the end means the layout was impossible.
def reorganize_string(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    heap = Heap(lambda a, b: b["count"] - a["count"])
    for char, count in counts.items():
        heap.push({"char": char, "count": count})
    result = []
    held = None
    while not heap.is_empty():
        entry = heap.pop()
        result.append(entry["char"])
        entry["count"] -= 1
        if held is not None:
            heap.push(held)
            held = None
        if entry["count"] > 0:
            held = entry
    return "" if held is not None else "".join(result)


def no_equal_neighbours(text):  # test helper
    return all(text[i] != text[i + 1] for i in range(len(text) - 1))


assert reorganize_string("aab") == "aba" and reorganize_string("aaab") == "" and reorganize_string("a") == "a" and reorganize_string("") == ""
rearranged = reorganize_string("vvvlo")
assert sorted(rearranged) == sorted("vvvlo") and no_equal_neighbours(rearranged)


# ---- 48 Pick the best projects ----------------------------------------------------------------------------
# Approach: always take the most profitable project you can afford. Projects you cannot afford yet wait in a min-heap
# ordered by the capital they need. Before each pick, move everything that became affordable into a max-heap ordered by
# profit, then pop the best.
def maximize_capital(k, starting_capital, profits, capitals):
    locked = Heap(lambda a, b: a[0] - b[0])  # (capital needed, profit)
    for capital, profit in zip(capitals, profits):
        locked.push((capital, profit))
    affordable = Heap(lambda a, b: b - a)  # profits
    money = starting_capital
    for _ in range(k):
        while not locked.is_empty() and locked.peek()[0] <= money:
            affordable.push(locked.pop()[1])
        if affordable.is_empty():
            break
        money += affordable.pop()
    return money


assert maximize_capital(2, 0, [1, 2, 3], [0, 1, 1]) == 4 and maximize_capital(3, 0, [1, 2, 3], [0, 1, 2]) == 6
assert maximize_capital(1, 0, [1, 2, 3], [1, 1, 2]) == 0 and maximize_capital(0, 5, [1], [0]) == 5


# ---- 49 Assign jobs to the earliest free worker -------------------------------------------------------------
# Approach: one entry per worker in a min-heap: the time when that worker becomes free (all 0 at the start). For each
# job pop the earliest free worker, start the job then, and push back the new free time. The answer is the latest
# finish time.
def finish_time_with_workers(durations, worker_count):
    free_times = Heap()
    for _ in range(worker_count):
        free_times.push(0)
    last_finish = 0
    for duration in durations:
        finish = free_times.pop() + duration
        free_times.push(finish)
        last_finish = max(last_finish, finish)
    return last_finish


assert finish_time_with_workers([5, 3, 4, 2], 2) == 7 and finish_time_with_workers([1, 1, 1, 1], 2) == 2
assert finish_time_with_workers([], 2) == 0 and finish_time_with_workers([4], 3) == 4


# ---- 50 Design a heap with update -----------------------------------------------------------------------
# Approach: a heap cannot find an item without scanning, so keep a dict `positions` from each id to its current index.
# EVERY swap updates BOTH positions. update changes the priority, then sifts up if it got smaller, otherwise down.
# (Without positions, update would have to scan all n entries first.)
class UpdatableMinHeap:
    def __init__(self):
        self.items = []  # entries {"id", "priority"}
        self.positions = {}  # id -> index in items

    def size(self):
        return len(self.items)

    def has(self, id):
        return id in self.positions

    def peek(self):
        return self.items[0] if self.items else None

    def swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]
        self.positions[self.items[i]["id"]] = i
        self.positions[self.items[j]["id"]] = j

    def sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index]["priority"] >= self.items[parent]["priority"]:
                break
            self.swap(index, parent)
            index = parent

    def sift_down(self, index):
        while 2 * index + 1 < len(self.items):
            child = 2 * index + 1
            if child + 1 < len(self.items) and self.items[child + 1]["priority"] < self.items[child]["priority"]:
                child += 1
            if self.items[child]["priority"] >= self.items[index]["priority"]:
                break
            self.swap(index, child)
            index = child

    def push(self, id, priority):
        self.items.append({"id": id, "priority": priority})
        self.positions[id] = len(self.items) - 1
        self.sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            return None
        top = self.items[0]
        last = self.items.pop()
        del self.positions[top["id"]]
        if self.items:
            self.items[0] = last
            self.positions[last["id"]] = 0
            self.sift_down(0)
        return top

    def update(self, id, new_priority):
        if id not in self.positions:
            return False
        index = self.positions[id]
        old_priority = self.items[index]["priority"]
        self.items[index]["priority"] = new_priority
        if new_priority < old_priority:
            self.sift_up(index)
        else:
            self.sift_down(index)
        return True


updatable = UpdatableMinHeap()
for id, priority in (("a", 5), ("b", 3), ("c", 8)):
    updatable.push(id, priority)
assert updatable.peek()["id"] == "b" and updatable.update("c", 1) is True and updatable.peek()["id"] == "c"
updatable.update("b", 10)
assert [updatable.pop()["id"] for _ in range(3)] == ["c", "a", "b"] and updatable.pop() is None
assert updatable.update("zzz", 1) is False and updatable.has("a") is False and updatable.size() == 0


print("OK")
