"""
PYTHON SOLUTIONS: Queues and Deques (all 50 practice problems)

JavaScript course, Phase 5, topic 5. The problems are in 05-data-structures/05-queues-and-deques/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (enqueue stays enqueue, isEmpty -> is_empty, toArray ->
to_array). undefined -> None, `throw new Error(...)` -> `raise IndexError(...)`, arrays -> lists.
"""


# ---- The Queue kit and the Deque kit (the Python versions of the kits in "How to use this file") ----
class Queue:
    """Array-based queue: the FRONT is items[head], the BACK is the end of the list."""

    def __init__(self):
        self.items = []
        self.head = 0  # dequeue moves this forward instead of sliding the items

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.head == len(self.items):
            return None  # empty
        value = self.items[self.head]
        self.head += 1
        return value

    def front(self):
        return self.items[self.head] if self.head < len(self.items) else None

    def is_empty(self):
        return self.head == len(self.items)

    def size(self):
        return len(self.items) - self.head

    def to_array(self):  # for tests: front to back, the order dequeue would return them
        return self.items[self.head:]


def queue_of(values):  # test helper: the FIRST value is at the front
    queue = Queue()
    for value in values:
        queue.enqueue(value)
    return queue


class Deque:
    """Array-based deque: the FRONT is items[0], the BACK is the end of the list."""

    def __init__(self):
        self.items = []

    def add_front(self, value):
        self.items.insert(0, value)

    def add_back(self, value):
        self.items.append(value)

    def remove_front(self):
        return self.items.pop(0) if self.items else None

    def remove_back(self):
        return self.items.pop() if self.items else None

    def peek_front(self):
        return self.items[0] if self.items else None

    def peek_back(self):
        return self.items[-1] if self.items else None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def to_array(self):
        return list(self.items)


def raises(error, func, *args):  # test helper: True when func(*args) raises `error`
    try:
        func(*args)
    except error:
        return True
    return False


# ---- 01, 02, 03 -- ArrayQueue: enqueue, size, is_empty, then front, then dequeue ------------------
# Approach: a list called items; the front is index 0, the back is the end. enqueue is append, dequeue is pop(0).
# pop(0) slides every other item (O(n)); problem 12 shows the head-index fix.
class ArrayQueue:
    def __init__(self):
        self.items = []  # every queue gets its OWN list

    def enqueue(self, value):
        self.items.append(value)

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def front(self):
        return self.items[0] if self.items else None  # test "is it empty", not "is the value falsy"

    def dequeue(self):
        return self.items.pop(0) if self.items else None


line = ArrayQueue()
assert line.is_empty() is True and line.size() == 0
line.enqueue("a")
line.enqueue("b")
assert line.size() == 2 and line.is_empty() is False and line.items == ["a", "b"]
line.enqueue("c")
assert line.front() == "a" and line.size() == 3 and ArrayQueue().front() is None
line = ArrayQueue()
for n in (1, 2, 3):
    line.enqueue(n)
assert line.dequeue() == 1 and line.dequeue() == 2 and line.size() == 1 and line.dequeue() == 3 and line.dequeue() is None
falsy = ArrayQueue()
for value in (0, "", False):
    falsy.enqueue(value)
assert falsy.front() == 0 and falsy.dequeue() == 0 and falsy.dequeue() == "" and falsy.dequeue() is False


# ---- 04 Replay the line -------------------------------------------------------------------------------
# Approach: apply each command to a new queue; dequeuing an empty queue is harmless with our kit.
def replay_line(commands):
    queue = Queue()
    for command in commands:
        if command[0] == "enqueue":
            queue.enqueue(command[1])
        else:
            queue.dequeue()
    return queue.to_array()


assert replay_line([["enqueue", "a"], ["enqueue", "b"], ["dequeue"], ["enqueue", "c"]]) == ["b", "c"]
assert replay_line([["dequeue"], ["enqueue", 5]]) == [5]


# ---- 05 Queue order versus stack order ---------------------------------------------------------------
# Approach: a queue gives items back in the order they went in, a stack reverses them. Let each structure
# do its own ordering: no reverse().
def drain_both(values):
    queue, stack = Queue(), []
    for value in values:
        queue.enqueue(value)
        stack.append(value)
    queue_order = []
    while not queue.is_empty():
        queue_order.append(queue.dequeue())
    stack_order = []
    while stack:
        stack_order.append(stack.pop())
    return [queue_order, stack_order]


assert drain_both([1, 2, 3]) == [[1, 2, 3], [3, 2, 1]] and drain_both([]) == [[], []]


# ---- 06, 07, 14 -- LinkedQueue: enqueue, size, is_empty, front, back, dequeue (and the fix) ----------
# Approach: head is the FRONT node, tail the BACK node. enqueue attaches after the tail (an empty queue's new
# node is both). dequeue moves head down; when that empties the queue, tail must be reset too (the bug in 14
# was forgetting exactly that, so the next enqueue attached to a node nobody could reach).
class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def enqueue(self, value):
        node = ListNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.count += 1

    def size(self):
        return self.count

    def is_empty(self):
        return self.count == 0

    def front(self):
        return self.head.value if self.head else None

    def back(self):
        return self.tail.value if self.tail else None

    def dequeue(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None  # the queue is empty again: forget the old back
        self.count -= 1
        return node.value

    def to_array(self):
        values, current = [], self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


lq = LinkedQueue()
for item in ("a", "b", "c"):
    lq.enqueue(item)
assert lq.head.value == "a" and lq.head.next.value == "b" and lq.tail.value == "c" and lq.size() == 3 and not lq.is_empty()
lq = LinkedQueue()
lq.enqueue(1)
lq.enqueue(2)
assert lq.front() == 1 and lq.back() == 2 and lq.dequeue() == 1 and lq.dequeue() == 2 and lq.dequeue() is None
assert lq.tail is None and lq.size() == 0
lq.enqueue(9)
assert lq.front() == 9 and lq.back() == 9
lq = LinkedQueue()
lq.enqueue("a")
assert lq.dequeue() == "a"
lq.enqueue("b")
assert lq.to_array() == ["b"] and lq.back() == "b" and lq.size() == 1  # problem 14's example


# ---- 08 Show the line front to back --------------------------------------------------------------------
# Approach: walk the nodes yourself from head; do not dequeue, so the queue is unchanged.
def line_to_string(queue):
    names, node = [], queue.head
    while node is not None:
        names.append(str(node.value))
        node = node.next
    return " -> ".join(names) if names else "(empty)"


lq = LinkedQueue()
assert line_to_string(lq) == "(empty)"
lq.enqueue("a")
lq.enqueue("b")
lq.enqueue("c")
assert line_to_string(lq) == "a -> b -> c" and lq.size() == 3
single = LinkedQueue()
single.enqueue(7)
assert line_to_string(single) == "7"


# ---- 09 Throw on an empty dequeue --------------------------------------------------------------------
# Approach: check is_empty() first and raise; callers can ask is_empty() before they try.
class StrictQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, value):
        self.items.append(value)

    def is_empty(self):
        return len(self.items) == 0

    def dequeue(self):
        if self.is_empty():
            raise IndexError("queue is empty")
        return self.items.pop(0)

    def front(self):
        if self.is_empty():
            raise IndexError("queue is empty")
        return self.items[0]


sq = StrictQueue()
sq.enqueue("a")
assert sq.front() == "a" and sq.dequeue() == "a" and raises(IndexError, sq.dequeue) and raises(IndexError, sq.front)


# ---- 10 Serve the first k ----------------------------------------------------------------------------
# Approach: dequeue while there are customers and fewer than k have been served.
def serve_first(queue, k):
    served = []
    while len(served) < k and not queue.is_empty():
        served.append(queue.dequeue())
    return served


q = queue_of(["a", "b", "c", "d"])
assert serve_first(q, 2) == ["a", "b"] and q.to_array() == ["c", "d"]
q = queue_of(["x"])
assert serve_first(q, 5) == ["x"] and q.is_empty() and serve_first(queue_of(["p", "q"]), 0) == []


# ---- 11 Answers to each command ----------------------------------------------------------------------
# Approach: run each command on a new queue; only dequeue, front and size produce an answer.
def answers_for(commands):
    queue, answers = Queue(), []
    for command in commands:
        kind = command[0]
        if kind == "enqueue":
            queue.enqueue(command[1])
        elif kind == "dequeue":
            answers.append(queue.dequeue())
        elif kind == "front":
            answers.append(queue.front())
        else:  # size
            answers.append(queue.size())
    return answers


assert answers_for([["enqueue", "a"], ["enqueue", "b"], ["front"], ["dequeue"], ["size"], ["dequeue"], ["dequeue"]]) == ["a", "a", 1, "b", None]
assert answers_for([["dequeue"]]) == [None]


# ---- 12 Head-index queue ----------------------------------------------------------------------------------
# Approach: never remove from the front. head is the index of the front item; dequeue reads it and moves head
# forward. O(1) per dequeue (the dead slots before head are cleaned up in problem 31).
class HeadIndexQueue:
    def __init__(self):
        self.items = []
        self.head = 0

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.items[self.head]
        self.head += 1
        return value

    def front(self):
        return self.items[self.head] if not self.is_empty() else None

    def size(self):
        return len(self.items) - self.head

    def is_empty(self):
        return self.head >= len(self.items)


hq = HeadIndexQueue()
for item in ("a", "b", "c"):
    hq.enqueue(item)
assert hq.dequeue() == "a" and hq.dequeue() == "b" and hq.front() == "c" and hq.size() == 1
assert len(hq.items) == 3 and hq.head == 2 and HeadIndexQueue().dequeue() is None


# ---- 13 Find a place in line --------------------------------------------------------------------------------
# Approach: take each person from the front, note a match, put them at the BACK. Read size() once before the
# loop; after exactly that many turns everyone is back in the original order.
def place_in_line(queue, name):
    place = -1
    for position in range(1, queue.size() + 1):
        person = queue.dequeue()
        if person == name and place == -1:
            place = position
        queue.enqueue(person)
    return place


q = queue_of(["Ana", "Ben", "Cy"])
assert place_in_line(q, "Cy") == 3 and q.to_array() == ["Ana", "Ben", "Cy"]
assert place_in_line(queue_of(["Ana", "Ben", "Cy"]), "Zed") == -1 and place_in_line(queue_of(["x", "y", "x"]), "x") == 1


# ---- 15 Alternate the lines ---------------------------------------------------------------------------------
# Approach: take one from the first line, then one from the second, while either has people; skip a line that
# ran out. The rest of the longer line then follows in order automatically.
def alternate_lines(first, second):
    merged = []
    while not first.is_empty() or not second.is_empty():
        if not first.is_empty():
            merged.append(first.dequeue())
        if not second.is_empty():
            merged.append(second.dequeue())
    return merged


assert alternate_lines(queue_of([1, 2, 3]), queue_of(["a", "b"])) == [1, "a", 2, "b", 3]
assert alternate_lines(queue_of([1]), queue_of(["a", "b", "c"])) == [1, "a", "b", "c"]
assert alternate_lines(queue_of([]), queue_of([])) == []


# ---- 16 Move a stack into a queue -----------------------------------------------------------------------
# Approach: pop every item (the TOP comes off first) and enqueue it: the top ends up at the front.
def stack_to_queue_order(stack):
    queue = Queue()
    while stack:
        queue.enqueue(stack.pop())
    return queue.to_array()


assert stack_to_queue_order([1, 2, 3]) == [3, 2, 1] and stack_to_queue_order([]) == []


# ---- 17, 18, 19, 20 -- ArrayDeque ------------------------------------------------------------------------
# Approach: the front is index 0, the back is the end of the list. add_back is append and remove_back is pop()
# (fast, O(1)); add_front is insert(0, ...) and remove_front is pop(0) (they slide every item, O(n)).
# Problem 20's bug: two methods used the wrong end of the list.
class ArrayDeque:
    def __init__(self):
        self.items = []

    def add_back(self, value):
        self.items.append(value)

    def add_front(self, value):
        self.items.insert(0, value)

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def peek_front(self):
        return self.items[0] if self.items else None

    def peek_back(self):
        return self.items[-1] if self.items else None

    def remove_front(self):
        return self.items.pop(0) if self.items else None

    def remove_back(self):
        return self.items.pop() if self.items else None

    def to_array(self):
        return list(self.items)


dq = ArrayDeque()
assert dq.is_empty() is True
dq.add_back(2)
dq.add_back(3)
dq.add_front(1)
assert dq.items == [1, 2, 3] and dq.size() == 3 and dq.is_empty() is False
dq = ArrayDeque()
dq.add_back("b")
dq.add_back("c")
dq.add_front("a")
assert dq.peek_front() == "a" and dq.peek_back() == "c" and dq.size() == 3
assert dq.remove_back() == "c" and dq.remove_front() == "a" and dq.size() == 1 and ArrayDeque().remove_back() is None
dq = ArrayDeque()
dq.add_back(1)
dq.add_back(2)
dq.add_front(0)
assert dq.to_array() == [0, 1, 2] and dq.remove_back() == 2 and dq.remove_front() == 0 and dq.peek_back() == 1


# ---- 19 Palindrome with a deque ---------------------------------------------------------------------------
# Approach: take one character from each end and compare; stop when fewer than two remain.
def is_palindrome_deque(text):
    deque = Deque()
    for char in text:
        deque.add_back(char)
    while deque.size() > 1:
        if deque.remove_front() != deque.remove_back():
            return False
    return True


assert is_palindrome_deque("level") is True and is_palindrome_deque("abca") is False and is_palindrome_deque("") is True
assert is_palindrome_deque("Aa") is False and is_palindrome_deque("a b a") is True


# ---- 21, 22 -- Circular queue ------------------------------------------------------------------------------
# Approach: a fixed list of slots allocated once. head is the slot of the front item and count is how many are
# stored. The slot for the next arrival is (head + count) % capacity: the remainder wraps back to slot 0.
class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.slots = [None] * capacity
        self.head = 0
        self.count = 0

    def enqueue(self, value):
        if self.is_full():
            return False
        self.slots[(self.head + self.count) % self.capacity] = value
        self.count += 1
        return True

    def is_full(self):
        return self.count == self.capacity

    def is_empty(self):
        return self.count == 0

    def size(self):
        return self.count

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.slots[self.head]
        self.slots[self.head] = None  # clear the slot
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return value

    def front(self):
        return None if self.is_empty() else self.slots[self.head]


ring = CircularQueue(3)
assert [ring.enqueue("a"), ring.enqueue("b"), ring.enqueue("c"), ring.enqueue("d")] == [True, True, True, False]
assert ring.is_full() and ring.size() == 3 and ring.dequeue() == "a" and ring.enqueue("d") is True
assert ring.slots == ["d", "b", "c"]
ring = CircularQueue(3)
for item in ("a", "b", "c"):
    ring.enqueue(item)
assert ring.dequeue() == "a" and ring.dequeue() == "b" and ring.head == 2
ring.enqueue("d")
ring.enqueue("e")
assert ring.front() == "c" and ring.dequeue() == "c" and ring.head == 0
assert ring.dequeue() == "d" and ring.dequeue() == "e" and ring.dequeue() is None and ring.front() is None


# ---- 23 Hot potato -------------------------------------------------------------------------------------
# Approach: each round, rotate the queue `passes` times (front to back); whoever is at the front is out.
def hot_potato(names, passes):
    queue = queue_of(names)
    order = []
    while queue.size() > 1:
        for _ in range(passes):
            queue.enqueue(queue.dequeue())
        order.append(queue.dequeue())
    order.append(queue.dequeue())  # the winner
    return order


assert hot_potato(["Mia", "Noah", "Omar", "Pia", "Quinn"], 3) == ["Pia", "Omar", "Quinn", "Noah", "Mia"]
assert hot_potato(["solo"], 4) == ["solo"]


# ---- 24 Printer queue ------------------------------------------------------------------------------------
# Approach: jobs wait in a queue. print takes the oldest. Cancel by rotating the queue size() times, keeping
# every job except the first one with that name, so the others stay in order.
def run_printer(commands):
    waiting = Queue()
    printed, pages = [], 0
    for command in commands:
        if command[0] == "submit":
            waiting.enqueue((command[1], command[2]))
        elif command[0] == "print":
            if not waiting.is_empty():
                name, count = waiting.dequeue()
                printed.append(name)
                pages += count
        else:  # cancel
            removed = False
            for _ in range(waiting.size()):
                job = waiting.dequeue()
                if job[0] == command[1] and not removed:
                    removed = True
                else:
                    waiting.enqueue(job)
    return {"printed": printed, "pages": pages, "waiting": [name for name, _ in waiting.to_array()]}


commands = [["submit", "report", 3], ["submit", "photo", 5], ["submit", "memo", 1], ["print"], ["cancel", "photo"], ["print"], ["submit", "slides", 2]]
assert run_printer(commands) == {"printed": ["report", "memo"], "pages": 4, "waiting": ["slides"]}
assert run_printer([["print"], ["cancel", "x"]]) == {"printed": [], "pages": 0, "waiting": []}


# ---- 25 Recent calls counter ---------------------------------------------------------------------------
# Approach: a queue of request times. Add the new one, then drop from the front everything older than
# time - 3000. Each request is added once and removed at most once.
class RecentCounter:
    def __init__(self):
        self.times = Queue()

    def ping(self, time):
        self.times.enqueue(time)
        while self.times.front() < time - 3000:
            self.times.dequeue()
        return self.times.size()


counter = RecentCounter()
assert [counter.ping(10), counter.ping(2500), counter.ping(3010), counter.ping(3011), counter.ping(6600)] == [1, 2, 3, 3, 1]


# ---- 26 Moving average of the last k ------------------------------------------------------------------
# Approach: keep the window in a queue and a running sum: add the new reading, subtract the one that leaves.
class MovingAverage:
    def __init__(self, k):
        self.k = k
        self.window = Queue()
        self.total = 0

    def next(self, value):
        self.window.enqueue(value)
        self.total += value
        if self.window.size() > self.k:
            self.total -= self.window.dequeue()
        return self.total / self.window.size()


avg = MovingAverage(3)
assert [avg.next(1), avg.next(3), avg.next(5), avg.next(7), avg.next(9)] == [1, 2, 3, 5, 7]


# ---- 27 Generate binary numbers ------------------------------------------------------------------------
# Approach: a queue of strings starting with "1". Take the front s, record it, enqueue s+"0" and s+"1".
def binary_numbers(n):
    queue = Queue()
    queue.enqueue("1")
    result = []
    for _ in range(n):
        s = queue.dequeue()
        result.append(s)
        queue.enqueue(s + "0")
        queue.enqueue(s + "1")
    return result


assert binary_numbers(5) == ["1", "10", "11", "100", "101"] and binary_numbers(0) == []
assert binary_numbers(40) == [bin(i)[2:] for i in range(1, 41)]


# ---- 28 Merge two sorted queues ------------------------------------------------------------------------
# Approach: compare the fronts and take the smaller (the first queue on a tie); then drain what is left.
def merge_sorted_queues(first, second):
    merged = []
    while not first.is_empty() and not second.is_empty():
        if first.front() <= second.front():
            merged.append(first.dequeue())
        else:
            merged.append(second.dequeue())
    while not first.is_empty():
        merged.append(first.dequeue())
    while not second.is_empty():
        merged.append(second.dequeue())
    return merged


assert merge_sorted_queues(queue_of([1, 4, 6]), queue_of([2, 3, 9])) == [1, 2, 3, 4, 6, 9]
assert merge_sorted_queues(queue_of([5, 5]), queue_of([5])) == [5, 5, 5] and merge_sorted_queues(queue_of([]), queue_of([7, 8])) == [7, 8]


# ---- 29 Take turns -----------------------------------------------------------------------------------
# Approach: a queue of playlist queues. Take the front playlist, play one song, and put the playlist back at
# the end only if it still has songs: an empty playlist drops out. (The input lists are not changed.)
def take_turns(playlists):
    rotation = Queue()
    for songs in playlists:
        if songs:
            rotation.enqueue(queue_of(songs))
    order = []
    while not rotation.is_empty():
        playlist = rotation.dequeue()
        order.append(playlist.dequeue())
        if not playlist.is_empty():
            rotation.enqueue(playlist)
    return order


original = [["a1", "a2", "a3"], ["b1"], ["c1", "c2"]]
assert take_turns(original) == ["a1", "b1", "c1", "a2", "c2", "a3"] and original[0] == ["a1", "a2", "a3"]
assert take_turns([[], ["x"]]) == ["x"] and take_turns([]) == []


# ---- 30 Greedy card game -----------------------------------------------------------------------------
# Approach: a deque of cards. On each turn take the larger end card (the front on a tie); players alternate.
def card_game(cards):
    deque = Deque()
    for card in cards:
        deque.add_back(card)
    scores = [0, 0]
    turn = 0
    while not deque.is_empty():
        if deque.peek_front() >= deque.peek_back():
            scores[turn] += deque.remove_front()
        else:
            scores[turn] += deque.remove_back()
        turn = 1 - turn
    return scores


assert card_game([4, 9, 2, 7]) == [16, 6] and card_game([5]) == [5, 0] and card_game([]) == [0, 0]


# ---- 31 Compact the head-index queue ---------------------------------------------------------------------
# Approach: after a successful dequeue, when the dead part (before head) is at least half the list, rebuild
# the list from the live items only and reset head to 0.
class CompactingQueue:
    def __init__(self):
        self.items = []
        self.head = 0

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.head >= len(self.items):
            return None
        value = self.items[self.head]
        self.head += 1
        if self.head * 2 >= len(self.items):
            self.items = self.items[self.head:]
            self.head = 0
        return value

    def front(self):
        return self.items[self.head] if self.head < len(self.items) else None

    def size(self):
        return len(self.items) - self.head


cq = CompactingQueue()
for item in "abcd":
    cq.enqueue(item)
assert cq.dequeue() == "a" and len(cq.items) == 4 and cq.head == 1
assert cq.dequeue() == "b" and cq.items == ["c", "d"] and cq.head == 0 and cq.front() == "c" and cq.size() == 2
assert CompactingQueue().dequeue() is None


# ---- 32 Queue from two stacks ------------------------------------------------------------------------------
# Approach: enqueue pushes on the inbox. For dequeue and front, the OLDEST item must be on top of the outbox:
# if the outbox is empty, pour the whole inbox into it (the pour reverses the order). Each item crosses once,
# so every operation is O(1) on average ("amortised").
class TwoStackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def enqueue(self, value):
        self.inbox.append(value)

    def refill(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def dequeue(self):
        self.refill()
        return self.outbox.pop() if self.outbox else None

    def front(self):
        self.refill()
        return self.outbox[-1] if self.outbox else None

    def size(self):
        return len(self.inbox) + len(self.outbox)

    def is_empty(self):
        return self.size() == 0


tq = TwoStackQueue()
for n in (1, 2, 3):
    tq.enqueue(n)
assert tq.dequeue() == 1
tq.enqueue(4)
assert [tq.dequeue(), tq.dequeue(), tq.dequeue(), tq.dequeue()] == [2, 3, 4, None]


# ---- 33 Count the transfers ------------------------------------------------------------------------------
# Approach: track only how many items each stack holds. A dequeue pours the inbox into an EMPTY outbox (that is
# `inbox` item moves); then it removes one item if there is any.
def count_transfers(operations):
    inbox = outbox = moves = 0
    for operation in operations:
        if operation == "enqueue":
            inbox += 1
        else:
            if outbox == 0 and inbox > 0:
                moves += inbox
                outbox, inbox = inbox, 0
            if outbox > 0:
                outbox -= 1
    return moves


assert count_transfers(["enqueue", "enqueue", "enqueue", "dequeue", "enqueue", "dequeue", "dequeue", "dequeue"]) == 4
assert count_transfers(["dequeue", "enqueue"]) == 0


# ---- 34 Stack from one queue ------------------------------------------------------------------------------
# Approach: keep the NEWEST item at the front. push enqueues the value, then rotates every older item behind
# it (count the rotations before the loop). pop and top then just use the front. push is O(n), pop is O(1).
class QueueStack:
    def __init__(self):
        self.queue = Queue()

    def push(self, value):
        older = self.queue.size()
        self.queue.enqueue(value)
        for _ in range(older):
            self.queue.enqueue(self.queue.dequeue())

    def pop(self):
        return self.queue.dequeue()

    def top(self):
        return self.queue.front()

    def size(self):
        return self.queue.size()

    def is_empty(self):
        return self.queue.is_empty()


qs = QueueStack()
for n in (1, 2, 3):
    qs.push(n)
assert qs.top() == 3 and qs.pop() == 3 and qs.pop() == 2
qs.push(9)
assert qs.pop() == 9 and qs.pop() == 1 and qs.pop() is None and qs.is_empty()


# ---- 35 Stack from two queues ----------------------------------------------------------------------------
# Approach: the opposite trade-off. push is just enqueue into main (newest at the back). To take the newest,
# move all but the last item into the empty helper, take the last, then swap the two queues' roles.
class TwoQueueStack:
    def __init__(self):
        self.main = Queue()
        self.helper = Queue()

    def push(self, value):
        self.main.enqueue(value)

    def _take_last(self):
        while self.main.size() > 1:
            self.helper.enqueue(self.main.dequeue())
        return self.main.dequeue()

    def pop(self):
        value = self._take_last()  # None when the stack is empty
        self.main, self.helper = self.helper, self.main
        return value

    def top(self):
        if self.main.is_empty():
            return None
        value = self._take_last()
        self.helper.enqueue(value)  # put it back, still the newest
        self.main, self.helper = self.helper, self.main
        return value

    def size(self):
        return self.main.size()

    def is_empty(self):
        return self.main.is_empty()


ts = TwoQueueStack()
for item in ("a", "b", "c"):
    ts.push(item)
assert ts.top() == "c" and ts.pop() == "c" and ts.pop() == "b"
ts.push("d")
assert ts.pop() == "d" and ts.pop() == "a" and ts.pop() is None and ts.helper.is_empty()


# ---- 36 Reverse the first k ------------------------------------------------------------------------------
# Approach: move the first k items onto a stack, move them back (now reversed, at the BACK), then rotate the
# remaining size - k items from the front to the back so the order is restored.
def reverse_first_k(queue, k):
    stack = []
    for _ in range(k):
        stack.append(queue.dequeue())
    while stack:
        queue.enqueue(stack.pop())
    for _ in range(queue.size() - k):
        queue.enqueue(queue.dequeue())


q = queue_of([1, 2, 3, 4, 5])
reverse_first_k(q, 3)
assert q.to_array() == [3, 2, 1, 4, 5]
q = queue_of([1, 2, 3])
reverse_first_k(q, 0)
assert q.to_array() == [1, 2, 3]
reverse_first_k(q, 3)
assert q.to_array() == [3, 2, 1]


# ---- 37 First unique character in a stream -------------------------------------------------------------
# Approach: counts says how often each character arrived; a queue holds candidates (enqueued the first time a
# character appears). To answer, drop repeated characters from the front. Each character enters and leaves once.
class UniqueTracker:
    def __init__(self):
        self.counts = {}
        self.candidates = Queue()

    def add(self, char):
        self.counts[char] = self.counts.get(char, 0) + 1
        if self.counts[char] == 1:
            self.candidates.enqueue(char)

    def first_unique(self):
        while not self.candidates.is_empty() and self.counts[self.candidates.front()] > 1:
            self.candidates.dequeue()
        return None if self.candidates.is_empty() else self.candidates.front()


tracker = UniqueTracker()
for char in "aba":
    tracker.add(char)
assert tracker.first_unique() == "b"
tracker.add("b")
assert tracker.first_unique() is None
tracker.add("c")
assert tracker.first_unique() == "c"


# ---- 38 Time needed to buy tickets -----------------------------------------------------------------------
# Approach: simulate. The queue holds (person, tickets still wanted). Each second the front buys one ticket and
# goes to the back if they still want more. Stop when person k leaves.
def time_to_buy(tickets, k):
    line = Queue()
    for person, wanted in enumerate(tickets):
        line.enqueue((person, wanted))
    seconds = 0
    while True:
        person, wanted = line.dequeue()
        seconds += 1
        wanted -= 1
        if wanted == 0:
            if person == k:
                return seconds
        else:
            line.enqueue((person, wanted))


assert time_to_buy([2, 3, 2], 2) == 6 and time_to_buy([5, 1, 1, 1], 0) == 8 and time_to_buy([1], 0) == 1


# ---- 39 Round robin scheduler -----------------------------------------------------------------------------
# Approach: the front job runs for min(quantum, what it still needs). The clock advances by that. A job with
# work left goes to the back; otherwise it finishes at the current clock.
def round_robin(jobs, quantum):
    queue = Queue()
    for name, burst in jobs:
        queue.enqueue((name, burst))
    clock = 0
    finished = []
    while not queue.is_empty():
        name, remaining = queue.dequeue()
        run = min(quantum, remaining)
        clock += run
        if remaining > run:
            queue.enqueue((name, remaining - run))
        else:
            finished.append([name, clock])
    return finished


assert round_robin([["A", 5], ["B", 2], ["C", 3]], 2) == [["B", 4], ["C", 9], ["A", 10]]
assert round_robin([["X", 3]], 5) == [["X", 3]]


# ---- 40 Deque with two indexes -----------------------------------------------------------------------------
# Approach: items live in a dict under whole-number keys. first is the key of the front item, after is one past
# the back. addFront moves first DOWN (keys may go negative), addBack moves after UP. size = after - first.
class IndexDeque:
    def __init__(self):
        self.items = {}
        self.first = 0
        self.after = 0

    def add_front(self, value):
        self.first -= 1
        self.items[self.first] = value

    def add_back(self, value):
        self.items[self.after] = value
        self.after += 1

    def remove_front(self):
        if self.is_empty():
            return None
        value = self.items.pop(self.first)  # pop removes the key as well
        self.first += 1
        return value

    def remove_back(self):
        if self.is_empty():
            return None
        self.after -= 1
        return self.items.pop(self.after)

    def is_empty(self):
        return self.after == self.first

    def size(self):
        return self.after - self.first

    def to_array(self):
        return [self.items[i] for i in range(self.first, self.after)]


idq = IndexDeque()
idq.add_back(2)
idq.add_back(3)
idq.add_front(1)
assert idq.to_array() == [1, 2, 3] and idq.first == -1 and idq.after == 2 and idq.size() == 3
assert idq.remove_front() == 1 and idq.remove_back() == 3 and idq.to_array() == [2] and len(idq.items) == idq.size()
assert IndexDeque().remove_back() is None and IndexDeque().remove_front() is None


# ---- 41 Linked deque ---------------------------------------------------------------------------------------
# Approach: a doubly linked list: every node knows prev and next, the deque keeps head, tail and count. Each
# move has two cases (the deque is empty, or it is not), and removing the last item must reset BOTH ends.
class DequeNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class LinkedDeque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def add_front(self, value):
        node = DequeNode(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self.count += 1

    def add_back(self, value):
        node = DequeNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.count += 1

    def remove_front(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        self.count -= 1
        return node.value

    def remove_back(self):
        if self.tail is None:
            return None
        node = self.tail
        self.tail = node.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        self.count -= 1
        return node.value

    def peek_front(self):
        return self.head.value if self.head else None

    def peek_back(self):
        return self.tail.value if self.tail else None

    def size(self):
        return self.count

    def to_array(self):
        values, node = [], self.head
        while node is not None:
            values.append(node.value)
            node = node.next
        return values

    def to_array_reversed(self):
        values, node = [], self.tail
        while node is not None:
            values.append(node.value)
            node = node.prev
        return values


ld = LinkedDeque()
ld.add_back(1)
ld.add_back(2)
ld.add_front(0)
assert ld.to_array() == [0, 1, 2] and ld.to_array_reversed() == [2, 1, 0]
assert ld.remove_front() == 0 and ld.remove_back() == 2 and ld.peek_front() == 1 and ld.peek_back() == 1 and ld.size() == 1
assert ld.remove_back() == 1 and ld.head is None and ld.tail is None and ld.remove_front() is None


# ---- 42 Circular deque ---------------------------------------------------------------------------------------
# Approach: the same ring as 21. add_back writes at (head + count) % capacity. add_front moves head ONE SLOT
# BACK, wrapping from 0 to the last slot, and writes there. (Python's % never gives a negative index.)
class CircularDeque:
    def __init__(self, capacity):
        self.capacity = capacity
        self.slots = [None] * capacity
        self.head = 0
        self.count = 0

    def is_full(self):
        return self.count == self.capacity

    def is_empty(self):
        return self.count == 0

    def size(self):
        return self.count

    def add_back(self, value):
        if self.is_full():
            return False
        self.slots[(self.head + self.count) % self.capacity] = value
        self.count += 1
        return True

    def add_front(self, value):
        if self.is_full():
            return False
        self.head = (self.head - 1) % self.capacity
        self.slots[self.head] = value
        self.count += 1
        return True

    def remove_front(self):
        if self.is_empty():
            return None
        value = self.slots[self.head]
        self.slots[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return value

    def remove_back(self):
        if self.is_empty():
            return None
        index = (self.head + self.count - 1) % self.capacity
        value = self.slots[index]
        self.slots[index] = None
        self.count -= 1
        return value

    def peek_front(self):
        return None if self.is_empty() else self.slots[self.head]

    def peek_back(self):
        return None if self.is_empty() else self.slots[(self.head + self.count - 1) % self.capacity]

    def to_array(self):
        return [self.slots[(self.head + i) % self.capacity] for i in range(self.count)]


cd = CircularDeque(3)
assert [cd.add_back(1), cd.add_back(2), cd.add_front(0), cd.add_back(9)] == [True, True, True, False]
assert cd.slots == [1, 2, 0] and cd.head == 2 and cd.to_array() == [0, 1, 2]
assert cd.peek_front() == 0 and cd.peek_back() == 2
assert cd.remove_back() == 2 and cd.remove_front() == 0 and cd.head == 0 and cd.to_array() == [1]
assert CircularDeque(2).remove_front() is None and CircularDeque(2).peek_back() is None


# ---- 43 Resizing circular queue --------------------------------------------------------------------------
# Approach: when the ring is full, allocate DOUBLE the slots and copy the items in queue order into slots
# 0, 1, 2... (so the front lands in slot 0 even if it was mid-ring), then set head to 0 and carry on.
class ResizingQueue:
    def __init__(self):
        self.slots = [None] * 2
        self.head = 0
        self.count = 0

    def grow(self):
        old = self.slots
        bigger = [None] * (len(old) * 2)
        for offset in range(self.count):
            bigger[offset] = old[(self.head + offset) % len(old)]
        self.slots = bigger
        self.head = 0

    def enqueue(self, value):
        if self.count == len(self.slots):
            self.grow()
        self.slots[(self.head + self.count) % len(self.slots)] = value
        self.count += 1

    def dequeue(self):
        if self.count == 0:
            return None
        value = self.slots[self.head]
        self.slots[self.head] = None
        self.head = (self.head + 1) % len(self.slots)
        self.count -= 1
        return value

    def front(self):
        return None if self.count == 0 else self.slots[self.head]

    def size(self):
        return self.count

    def to_array(self):
        return [self.slots[(self.head + i) % len(self.slots)] for i in range(self.count)]


rq = ResizingQueue()
rq.enqueue("a")
rq.enqueue("b")
assert len(rq.slots) == 2 and rq.dequeue() == "a" and rq.head == 1
rq.enqueue("c")
assert rq.slots == ["c", "b"]
rq.enqueue("d")
assert len(rq.slots) == 4 and rq.slots == ["b", "c", "d", None] and rq.head == 0 and rq.to_array() == ["b", "c", "d"]
many = ResizingQueue()
for n in range(100):
    many.enqueue(n)
assert many.to_array() == list(range(100)) and many.front() == 0 and many.size() == 100


# ---- 44 Students and sandwiches ------------------------------------------------------------------------
# Approach: the student at the front takes the top sandwich if they prefer it, otherwise goes to the back.
# A counter of consecutive refusals stops the loop: when it equals the queue size, nobody wants the top one.
def unable_to_eat(students, sandwiches):
    queue = queue_of(students)
    served = refusals = 0
    while not queue.is_empty() and refusals < queue.size():
        student = queue.dequeue()
        if student == sandwiches[served]:
            served += 1
            refusals = 0
        else:
            queue.enqueue(student)
            refusals += 1
    return queue.size()


assert unable_to_eat([1, 1, 0, 0], [0, 1, 0, 1]) == 0
assert unable_to_eat([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]) == 3 and unable_to_eat([1, 1], [0, 0]) == 2


# ---- 45 Reveal cards in increasing order -------------------------------------------------------------
# Approach: simulate the process on POSITIONS. Sort a copy; for each value in increasing order, the position
# at the front of the queue is where that card must sit; then move the next position to the back.
def reveal_order(deck):
    positions = queue_of(range(len(deck)))
    arranged = [None] * len(deck)
    for value in sorted(deck):
        arranged[positions.dequeue()] = value
        if not positions.is_empty():
            positions.enqueue(positions.dequeue())
    return arranged


assert reveal_order([17, 13, 11, 2, 3, 5, 7]) == [2, 13, 3, 11, 5, 17, 7]
assert reveal_order([3, 1, 2]) == [1, 3, 2] and reveal_order([5]) == [5] and reveal_order([]) == []


# ---- 46 Senate voting --------------------------------------------------------------------------------------
# Approach: one queue of POSITIONS per party. Compare the two fronts: the smaller position votes first and bans
# the other. The winner is re-enqueued at position + n (their turn in the next round).
def winning_party(senate):
    radiant, dire = Queue(), Queue()
    for position, party in enumerate(senate):
        (radiant if party == "R" else dire).enqueue(position)
    n = len(senate)
    while not radiant.is_empty() and not dire.is_empty():
        r, d = radiant.dequeue(), dire.dequeue()
        if r < d:
            radiant.enqueue(r + n)
        else:
            dire.enqueue(d + n)
    return "Radiant" if not radiant.is_empty() else "Dire"


assert winning_party("RD") == "Radiant" and winning_party("RDD") == "Dire" and winning_party("DDRRR") == "Dire"


# ---- 47 Single teller: waiting times ------------------------------------------------------------------
# Approach: a clock, a queue of customers who have arrived, and an index of the next one who has not. When the
# queue is empty the clock jumps to the next arrival.
def waiting_times(customers):
    waits = [0] * len(customers)
    waiting = Queue()
    clock = next_arrival = 0
    served = 0
    while served < len(customers):
        while next_arrival < len(customers) and customers[next_arrival][0] <= clock:
            waiting.enqueue(next_arrival)
            next_arrival += 1
        if waiting.is_empty():
            clock = customers[next_arrival][0]
            continue
        who = waiting.dequeue()
        waits[who] = clock - customers[who][0]
        clock += customers[who][1]
        served += 1
    return waits


assert waiting_times([[0, 3], [1, 2], [2, 1], [10, 2]]) == [0, 2, 3, 0]
assert waiting_times([[5, 1]]) == [0] and waiting_times([]) == []


# ---- 48 Interleave the halves of a queue ------------------------------------------------------------------
# Approach: move the first half into a helper queue. Then n times: enqueue the next first-half item, then
# move the front of the queue (a second-half item) to the back. The queue ends up a1 b1 a2 b2 ...
def interleave_halves(queue):
    half = queue.size() // 2
    helper = Queue()
    for _ in range(half):
        helper.enqueue(queue.dequeue())
    for _ in range(half):
        queue.enqueue(helper.dequeue())
        queue.enqueue(queue.dequeue())


q = queue_of([1, 2, 3, 4, 5, 6])
interleave_halves(q)
assert q.to_array() == [1, 4, 2, 5, 3, 6]
q = queue_of([1, 2, 3, 4])
interleave_halves(q)
assert q.to_array() == [1, 3, 2, 4]
q = queue_of([])
interleave_halves(q)
assert q.to_array() == []


# ---- 49 Bounded undo history -------------------------------------------------------------------------------
# Approach: a deque. record adds at the BACK; if there are now more than `limit` actions, forget the oldest
# (the FRONT). undo removes the newest (the BACK).
class UndoHistory:
    def __init__(self, limit):
        self.limit = limit
        self.actions = Deque()

    def record(self, action):
        self.actions.add_back(action)
        if self.actions.size() > self.limit:
            self.actions.remove_front()

    def undo(self):
        return self.actions.remove_back()

    def size(self):
        return self.actions.size()

    def history(self):
        return self.actions.to_array()


undo = UndoHistory(3)
for action in "abcd":
    undo.record(action)
assert undo.history() == ["b", "c", "d"] and undo.undo() == "d" and undo.undo() == "c"
undo.record("e")
assert undo.history() == ["b", "e"] and undo.size() == 2
assert undo.undo() == "e" and undo.undo() == "b" and undo.undo() is None


# ---- 50 Design a music player queue --------------------------------------------------------------------
# Approach: a deque of songs waiting (up_next), a stack of songs played (history) and the current song.
# next(): current goes onto history, the front of up_next becomes current. previous(): current goes back to the
# FRONT of up_next and the top of history becomes current.
class MusicPlayer:
    def __init__(self):
        self.up_next = Deque()
        self.history = []
        self._current = None

    def add_to_queue(self, song):
        self.up_next.add_back(song)

    def play_next(self, song):
        self.up_next.add_front(song)

    def next(self):
        if self.up_next.is_empty():
            return None
        if self._current is not None:
            self.history.append(self._current)
        self._current = self.up_next.remove_front()
        return self._current

    def previous(self):
        if not self.history:
            return None
        if self._current is not None:
            self.up_next.add_front(self._current)
        self._current = self.history.pop()
        return self._current

    def current(self):
        return self._current

    def upcoming(self):
        return self.up_next.to_array()


player = MusicPlayer()
player.add_to_queue("A")
player.add_to_queue("B")
player.play_next("X")
assert player.upcoming() == ["X", "A", "B"]
assert player.next() == "X" and player.next() == "A" and player.current() == "A"
assert player.previous() == "X" and player.upcoming() == ["A", "B"]
assert player.next() == "A" and player.next() == "B" and player.next() is None and player.current() == "B"
assert MusicPlayer().previous() is None and MusicPlayer().next() is None


print("OK")
