"""
PYTHON SOLUTIONS: Stacks (all 50 practice problems)

JavaScript course, Phase 5, topic 4. The problems are in 05-data-structures/04-stacks/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution below has the approach in one or two lines, the code, and a few
`assert` lines copied from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (reverseWithStack -> reverse_with_stack, isEmpty ->
is_empty). Translations you will see: undefined -> None, `throw new RangeError(...)` -> `raise IndexError(...)`,
arrays -> lists (a list used with append() and pop() is a fine stack).
"""


# ---- The Stack kit (the Python version of the kit in "How to use this file") -----------------
class Stack:
    """Array-based stack: the top is the END of the list."""

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop() if self.items else None  # None when the stack is empty

    def peek(self):
        return self.items[-1] if self.items else None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def to_array(self):  # for tests: the items from the top down, the order pop would return them
        return self.items[::-1]


def stack_of(values):  # test helper: pushes left to right, so the LAST value ends on top
    stack = Stack()
    for value in values:
        stack.push(value)
    return stack


def raises(error, func, *args):  # test helper: True when func(*args) raises `error`
    try:
        func(*args)
    except error:
        return True
    return False


# ---- 01, 02, 03 -- ArrayStack: push, size, is_empty, then peek, then pop -------------------------
# Approach: a list called items; the top is its last element, so push is append and pop is list.pop().
# Cost: O(1) for every operation.
class ArrayStack:
    def __init__(self):
        self.items = []  # every stack gets its OWN list (never share one at class level)

    def push(self, value):
        self.items.append(value)

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        return self.items[-1] if self.items else None  # test "is it empty", not "is the value falsy"

    def pop(self):
        return self.items.pop() if self.items else None


s = ArrayStack()
assert s.is_empty() is True and s.size() == 0
s.push("a")
s.push("b")
assert s.size() == 2 and s.is_empty() is False
s.push("c")
assert s.peek() == "c" and s.size() == 3 and ArrayStack().peek() is None
z = ArrayStack()
for falsy in (0, "", False):
    z.push(falsy)
assert z.peek() is False and z.pop() is False and z.pop() == "" and z.pop() == 0 and z.pop() is None
assert ArrayStack().items is not ArrayStack().items


# ---- 04 Replay the commands --------------------------------------------------------------------
# Approach: apply each command to a new stack; a pop on an empty stack is harmless with our kit.
def replay_commands(commands):
    stack = Stack()
    for command in commands:
        if command[0] == "push":
            stack.push(command[1])
        else:
            stack.pop()
    return stack.to_array()


assert replay_commands([["push", 1], ["push", 2], ["push", 3], ["pop"], ["push", 9]]) == [9, 2, 1]
assert replay_commands([["pop"], ["push", 5]]) == [5]


# ---- 05 Reverse text using a stack ----------------------------------------------------------------
# Approach: push every character, then pop them all into the result: last in, first out reverses them.
# Cost: O(n) time and space.
def reverse_with_stack(text):
    stack = Stack()
    for char in text:
        stack.push(char)
    out = []
    while not stack.is_empty():
        out.append(stack.pop())
    return "".join(out)  # join once; building a string with += in a loop is slower


assert reverse_with_stack("stack") == "kcats" and reverse_with_stack("") == ""


# ---- 06, 07, 08 -- LinkedStack: push, size, is_empty, peek, pop, to_array ----------------------
# Approach: the TOP is the head node. push makes a node that already points at the old head. pop moves the
# head one node down. to_array walks the nodes without removing them.
class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    def __init__(self):
        self.head = None
        self.count = 0

    def push(self, value):
        self.head = ListNode(value, self.head)
        self.count += 1

    def size(self):
        return self.count

    def is_empty(self):
        return self.head is None

    def peek(self):
        return self.head.value if self.head else None

    def pop(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        self.count -= 1
        return node.value

    def to_array(self):
        values, current = [], self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


ls = LinkedStack()
assert ls.is_empty() and ls.size() == 0 and ls.to_array() == []
for item in ("a", "b", "c"):
    ls.push(item)
assert ls.head.value == "c" and ls.head.next.value == "b" and ls.head.next.next.next is None
assert ls.size() == 3 and not ls.is_empty() and ls.to_array() == ["c", "b", "a"]
ls = LinkedStack()
ls.push(10)
ls.push(20)
assert ls.peek() == 20 and ls.pop() == 20 and ls.pop() == 10
assert ls.pop() is None and ls.head is None and ls.size() == 0


# ---- 09 Throw on an empty pop -------------------------------------------------------------------
# Approach: check is_empty() first and raise; callers can still ask is_empty() to avoid the error.
class StrictStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def is_empty(self):
        return len(self.items) == 0

    def pop(self):
        if self.is_empty():
            raise IndexError("stack is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("stack is empty")
        return self.items[-1]


ss = StrictStack()
ss.push(5)
assert ss.peek() == 5 and ss.pop() == 5
assert raises(IndexError, ss.pop) and raises(IndexError, ss.peek)


# ---- 10 Drain a stack -----------------------------------------------------------------------------
# Approach: while it is not empty, pop. Each pass removes an item, so the loop must end.
def drain_stack(stack):
    popped = []
    while not stack.is_empty():
        popped.append(stack.pop())
    return popped


d = stack_of([1, 2, 3])
assert drain_stack(d) == [3, 2, 1] and d.is_empty() and drain_stack(stack_of([])) == []


# ---- 11 Move the top item ---------------------------------------------------------------------------
# Approach: if there is something to move, pop it and push it; report whether anything moved.
def move_top_item(from_stack, to_stack):
    if from_stack.is_empty():
        return False
    to_stack.push(from_stack.pop())
    return True


a, b = stack_of([1, 2, 3]), stack_of([9])
assert move_top_item(a, b) is True and a.to_array() == [2, 1] and b.to_array() == [3, 9]
assert move_top_item(stack_of([]), b) is False and b.to_array() == [3, 9]


# ---- 12 Swap the top two ------------------------------------------------------------------------------
# Approach: pop both, push the first-popped back FIRST so the second-popped ends on top.
def swap_top_two(stack):
    if stack.size() < 2:
        return False
    first = stack.pop()
    second = stack.pop()
    stack.push(first)
    stack.push(second)
    return True


s = stack_of([1, 2, 3])
assert swap_top_two(s) is True and s.to_array() == [2, 3, 1]
s = stack_of([7])
assert swap_top_two(s) is False and s.to_array() == [7]


# ---- 13 Duplicate the top ---------------------------------------------------------------------------
# Approach: decide "empty" with is_empty(), never from the peeked value (0, "" and False are real items).
def duplicate_top(stack):
    if stack.is_empty():
        return False
    stack.push(stack.peek())
    return True


s = stack_of([1, 2])
assert duplicate_top(s) is True and s.to_array() == [2, 2, 1]
s = stack_of([0])
assert duplicate_top(s) is True and s.to_array() == [0, 0] and duplicate_top(stack_of([])) is False


# ---- 14 Pop until a value ---------------------------------------------------------------------------
# Approach: pop while the top is not the target, counting. If the stack runs out, the target was never there.
def pop_until(stack, target):
    removed = 0
    while not stack.is_empty():
        if stack.peek() == target:
            return removed
        stack.pop()
        removed += 1
    return -1


s = stack_of([5, 8, 3, 1])
assert pop_until(s, 8) == 2 and s.to_array() == [8, 5]
assert pop_until(stack_of([4]), 4) == 0
s = stack_of([1, 2])
assert pop_until(s, 9) == -1 and s.is_empty()


# ---- 15 A stack that can fill up ----------------------------------------------------------------------
# Approach: compare size with capacity before adding; a full stack changes nothing and says False.
class BoundedStack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def push(self, value):
        if self.is_full():
            return False
        self.items.append(value)
        return True

    def is_full(self):
        return len(self.items) >= self.capacity  # capacity 0 is always full

    def pop(self):
        return self.items.pop() if self.items else None

    def size(self):
        return len(self.items)


bs = BoundedStack(2)
assert bs.push("a") is True and bs.push("b") is True and bs.push("c") is False
assert bs.is_full() and bs.size() == 2 and bs.pop() == "b" and bs.push("c") is True
assert BoundedStack(0).is_full() and BoundedStack(0).push(1) is False


# ---- 16 Read a linked list backwards -------------------------------------------------------------------
# Approach: walk forward pushing every value, then pop them all: the last node comes out first.
def values_backwards(head):
    stack = Stack()
    node = head
    while node is not None:
        stack.push(node.value)
        node = node.next
    return drain_stack(stack)


chain = ListNode(1, ListNode(2, ListNode(3)))
assert values_backwards(chain) == [3, 2, 1] and values_backwards(None) == []
assert chain.next.next.next is None and chain.value == 1  # the list itself is unchanged


# ---- 17 Apply one operator ------------------------------------------------------------------------------
# Approach: the number popped FIRST is the RIGHT operand. Check the size before popping anything.
def apply_operator(stack, operator):
    if stack.size() < 2:
        return False
    right = stack.pop()
    left = stack.pop()
    if operator == "+":
        stack.push(left + right)
    elif operator == "-":
        stack.push(left - right)
    elif operator == "*":
        stack.push(left * right)
    else:
        stack.push(left / right)  # ordinary division, like JavaScript's /
    return True


s = stack_of([8, 2])
assert apply_operator(s, "-") is True and s.to_array() == [6]
s = stack_of([2, 8])
assert apply_operator(s, "-") is True and s.to_array() == [-6]
s = stack_of([7])
assert apply_operator(s, "+") is False and s.to_array() == [7]
s = stack_of([6, 3])
assert apply_operator(s, "/") is True and s.to_array() == [2]


# ---- 18 Factorial with your own stack -----------------------------------------------------------------
# Approach: push the waiting multipliers n .. 1 (1 ends on top), then pop and multiply, starting from 1.
def factorial_with_stack(n):
    stack = Stack()
    for number in range(n, 0, -1):
        stack.push(number)
    result = 1
    while not stack.is_empty():
        result *= stack.pop()
    return result


assert factorial_with_stack(4) == 24 and factorial_with_stack(1) == 1 and factorial_with_stack(0) == 1


# ---- 19 Fix the queue-like pop --------------------------------------------------------------------------
# Approach: pop and peek must use the SAME end that push uses: the end of the list. Never pop(0).
class FixedStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop() if self.items else None  # the buggy version used self.items.pop(0)

    def peek(self):
        return self.items[-1] if self.items else None

    def size(self):
        return len(self.items)


fs = FixedStack()
for n in (1, 2, 3):
    fs.push(n)
assert fs.peek() == 3 and fs.pop() == 3 and fs.pop() == 2 and fs.size() == 1 and fs.pop() == 1 and fs.pop() is None


# ---- 20 Look at the top three -----------------------------------------------------------------------------
# Approach: pop up to three into a list, then push them back in REVERSE of popping order.
def top_three(stack):
    taken = []
    while len(taken) < 3 and not stack.is_empty():
        taken.append(stack.pop())
    for value in reversed(taken):
        stack.push(value)
    return taken


s = stack_of([1, 2, 3, 4, 5])
assert top_three(s) == [5, 4, 3] and s.to_array() == [5, 4, 3, 2, 1]
assert top_three(stack_of([7, 8])) == [8, 7] and top_three(stack_of([])) == []


# ---- 21 Brackets inside quotes ----------------------------------------------------------------------------
# Approach: a flag "inside quotes" toggles on every double quote; only count brackets while it is off.
def is_balanced_outside_quotes(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    in_quotes = False
    for char in text:
        if char == '"':
            in_quotes = not in_quotes
        elif in_quotes:
            continue
        elif char in "([{":
            stack.push(char)
        elif char in pairs:
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    return stack.is_empty()  # anything left over is an opener that never closed


assert is_balanced_outside_quotes('print("(")') is True
assert is_balanced_outside_quotes('f("a" + [1, (2)])') is True
assert is_balanced_outside_quotes('")"(') is False


# ---- 22 Safe postfix calculator --------------------------------------------------------------------------
# Approach: numbers are pushed; an operator pops right then left. Anything invalid returns None.
# Division truncates toward zero, which Python's // does not (it floors), so divide the absolute values.
def evaluate_postfix_safely(tokens):
    stack = Stack()
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            if stack.size() < 2:
                return None
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.push(left + right)
            elif token == "-":
                stack.push(left - right)
            elif token == "*":
                stack.push(left * right)
            else:
                if right == 0:
                    return None
                quotient = abs(left) // abs(right)
                stack.push(-quotient if (left < 0) != (right < 0) else quotient)
        else:
            stack.push(int(token))
    return stack.pop() if stack.size() == 1 else None


assert evaluate_postfix_safely(["4", "13", "5", "/", "+"]) == 6
assert evaluate_postfix_safely(["7", "-2", "/"]) == -3
assert evaluate_postfix_safely(["1", "+"]) is None and evaluate_postfix_safely(["1", "2"]) is None
assert evaluate_postfix_safely([]) is None and evaluate_postfix_safely(["4", "0", "/"]) is None


# ---- 23 Reverse a stack with two spares ----------------------------------------------------------------
# Approach: each full move reverses the order. Three moves (stack -> A -> B -> stack) reverse it overall.
def reverse_stack(stack):
    spare_a, spare_b = Stack(), Stack()
    while not stack.is_empty():
        spare_a.push(stack.pop())  # reversed
    while not spare_a.is_empty():
        spare_b.push(spare_a.pop())  # back to the original order
    while not spare_b.is_empty():
        stack.push(spare_b.pop())  # reversed again: the old bottom is now on top


s = stack_of([1, 2, 3])
reverse_stack(s)
assert s.to_array() == [1, 2, 3]
s = stack_of([])
reverse_stack(s)
assert s.is_empty()


# ---- 24 Undo a bank transaction -----------------------------------------------------------------------
# Approach: every successful action is recorded on a stack as a small dict; undo applies the opposite.
class Account:
    def __init__(self):
        self.balance = 0
        self.history = Stack()

    def deposit(self, amount):
        self.balance += amount
        self.history.push({"kind": "deposit", "amount": amount})

    def withdraw(self, amount):
        if amount > self.balance:
            return False  # refused: no change, nothing recorded
        self.balance -= amount
        self.history.push({"kind": "withdraw", "amount": amount})
        return True

    def undo(self):
        if self.history.is_empty():
            return False
        record = self.history.pop()
        self.balance += record["amount"] if record["kind"] == "withdraw" else -record["amount"]
        return True


acct = Account()
acct.deposit(50)
assert acct.withdraw(20) is True and acct.balance == 30
assert acct.withdraw(100) is False and acct.balance == 30
assert acct.undo() is True and acct.balance == 50 and acct.undo() is True and acct.balance == 0 and acct.undo() is False


# ---- 25 Browser back button ---------------------------------------------------------------------------
# Approach: the current page is a variable; the pages you LEFT sit on a stack.
class BackHistory:
    def __init__(self, home_page):
        self.current = home_page
        self.left = Stack()

    def visit(self, page):
        self.left.push(self.current)
        self.current = page

    def back(self):
        if not self.left.is_empty():
            self.current = self.left.pop()
        return self.current

    def current_page(self):
        return self.current


browser = BackHistory("home")
browser.visit("news")
browser.visit("sport")
assert browser.current_page() == "sport"
assert browser.back() == "news" and browser.back() == "home" and browser.back() == "home"


# ---- 26 Baseball game scores -----------------------------------------------------------------------------
# Approach: keep recorded scores on a stack: C pops, D pushes double the top, + pushes the top two summed.
def total_baseball_score(operations):
    scores = Stack()
    for operation in operations:
        if operation == "C":
            scores.pop()
        elif operation == "D":
            scores.push(2 * scores.peek())
        elif operation == "+":
            top = scores.pop()
            second = scores.peek()
            scores.push(top)  # put the top back: both old scores stay recorded
            scores.push(top + second)
        else:
            scores.push(int(operation))
    return sum(scores.items)


assert total_baseball_score(["5", "2", "C", "D", "+"]) == 30
assert total_baseball_score(["5", "-2", "4", "C", "D", "9", "+", "+"]) == 27


# ---- 27 Simplify a file path ------------------------------------------------------------------------------
# Approach: split on "/"; a name is pushed, ".." pops (if anything is there), "." and empty parts are ignored.
def simplify_path(path):
    stack = []
    for part in path.split("/"):
        if part == "..":
            if stack:
                stack.pop()
        elif part and part != ".":
            stack.append(part)
    return "/" + "/".join(stack)


assert simplify_path("/a/./b/../../c/") == "/c" and simplify_path("/home//foo/") == "/home/foo"
assert simplify_path("/../") == "/" and simplify_path("/...") == "/..."


# ---- 28 Clear the digits ---------------------------------------------------------------------------------
# Approach: one pass; a digit pops the last surviving letter, any other character is pushed.
def clear_digits(text):
    stack = []
    for char in text:
        if char.isdigit():
            stack.pop()
        else:
            stack.append(char)
    return "".join(stack)


assert clear_digits("abc") == "abc" and clear_digits("cb34") == "" and clear_digits("a1b2c") == "c"


# ---- 29 Copy a stack in order ---------------------------------------------------------------------------
# Approach: move everything to a spare (reversed), then move it back one item at a time, pushing each item
# onto BOTH the source and the copy: the second reversal restores the original order in both.
def copy_stack(source):
    spare, copy = Stack(), Stack()
    while not source.is_empty():
        spare.push(source.pop())
    while not spare.is_empty():
        value = spare.pop()
        source.push(value)
        copy.push(value)
    return copy


original = stack_of([1, 2, 3])
copied = copy_stack(original)
assert copied.to_array() == [3, 2, 1] and original.to_array() == [3, 2, 1] and copied is not original
assert copy_stack(stack_of([])).is_empty()


# ---- 30 Insert into a sorted stack ----------------------------------------------------------------------
# Approach: lift the smaller items onto a spare stack, push the value, put the spare items back.
def insert_into_sorted_stack(stack, value):
    spare = Stack()
    while not stack.is_empty() and stack.peek() < value:
        spare.push(stack.pop())
    stack.push(value)
    while not spare.is_empty():
        stack.push(spare.pop())


s = Stack()
for n in (8, 5, 3, 1):  # pushed biggest first so the smallest is on top
    s.push(n)
insert_into_sorted_stack(s, 4)
assert s.to_array() == [1, 3, 4, 5, 8]
insert_into_sorted_stack(s, 0)
assert s.to_array() == [0, 1, 3, 4, 5, 8]
insert_into_sorted_stack(s, 9)
assert s.to_array() == [0, 1, 3, 4, 5, 8, 9]


# ---- 31 A stack that knows its minimum ------------------------------------------------------------------
# Approach: a second stack stores, at every level, the smallest value at or below that level.
class MinStack:
    def __init__(self):
        self.values = Stack()
        self.minimums = Stack()

    def push(self, value):
        self.minimums.push(value if self.minimums.is_empty() else min(value, self.minimums.peek()))
        self.values.push(value)

    def pop(self):
        self.minimums.pop()
        return self.values.pop()

    def peek(self):
        return self.values.peek()

    def get_min(self):
        return self.minimums.peek()


ms = MinStack()
for n in (5, 3, 7):
    ms.push(n)
assert ms.get_min() == 3 and ms.pop() == 7 and ms.get_min() == 3 and ms.pop() == 3 and ms.get_min() == 5
assert MinStack().get_min() is None and MinStack().pop() is None


# ---- 32 Undo and redo a shopping cart -------------------------------------------------------------------
# Approach: an undo stack of records and a redo stack. A new action clears the redo stack.
class ShoppingCart:
    def __init__(self):
        self._items = []
        self.undo_stack = Stack()
        self.redo_stack = Stack()

    def items(self):
        return list(self._items)  # a copy

    def _record(self, record):
        self.undo_stack.push(record)
        self.redo_stack = Stack()  # a new action ends the redo history

    def add(self, item):
        self._items.append(item)
        self._record({"kind": "add", "item": item})

    def remove_last_item(self):
        if not self._items:
            return False
        self._record({"kind": "remove", "item": self._items.pop()})
        return True

    def empty_cart(self):
        if not self._items:
            return False
        self._record({"kind": "empty", "items": self._items})
        self._items = []
        return True

    def _apply(self, record, forward):  # forward=True does the action, False reverses it
        kind = record["kind"]
        if kind == "add":
            if forward:
                self._items.append(record["item"])
            else:
                self._items.pop()
        elif kind == "remove":
            if forward:
                self._items.pop()
            else:
                self._items.append(record["item"])
        else:  # "empty"
            self._items = [] if forward else list(record["items"])

    def undo(self):
        if self.undo_stack.is_empty():
            return False
        record = self.undo_stack.pop()
        self._apply(record, False)
        self.redo_stack.push(record)
        return True

    def redo(self):
        if self.redo_stack.is_empty():
            return False
        record = self.redo_stack.pop()
        self._apply(record, True)
        self.undo_stack.push(record)
        return True


cart = ShoppingCart()
cart.add("milk")
cart.add("eggs")
cart.empty_cart()
assert cart.items() == []
assert cart.undo() is True and cart.items() == ["milk", "eggs"]
assert cart.undo() is True and cart.items() == ["milk"]
assert cart.redo() is True and cart.items() == ["milk", "eggs"]
cart.add("tea")
assert cart.redo() is False and cart.items() == ["milk", "eggs", "tea"]
assert ShoppingCart().undo() is False and ShoppingCart().remove_last_item() is False and ShoppingCart().empty_cart() is False


# ---- 33 Browser history with forward -------------------------------------------------------------------
# Approach: the current page, a stack of pages behind you and a stack of pages ahead. Visiting empties ahead.
class BrowserHistory:
    def __init__(self, home_page):
        self.page = home_page
        self.behind = Stack()
        self.ahead = Stack()

    def visit(self, url):
        self.behind.push(self.page)
        self.page = url
        self.ahead = Stack()  # the forward history is erased

    def back(self, steps):
        while steps > 0 and not self.behind.is_empty():
            self.ahead.push(self.page)
            self.page = self.behind.pop()
            steps -= 1
        return self.page

    def forward(self, steps):
        while steps > 0 and not self.ahead.is_empty():
            self.behind.push(self.page)
            self.page = self.ahead.pop()
            steps -= 1
        return self.page

    def current(self):
        return self.page


hist = BrowserHistory("home")
for url in ("a", "b", "c"):
    hist.visit(url)
assert hist.back(1) == "b" and hist.back(1) == "a" and hist.forward(1) == "b"
hist.visit("d")
assert hist.forward(2) == "d" and hist.back(2) == "a" and hist.back(7) == "home" and hist.current() == "home"


# ---- 34 Check matching HTML tags ----------------------------------------------------------------------
# Approach: push opening tag names; a closing tag must equal the newest open one. Text is ignored.
def has_matching_tags(html):
    stack = Stack()
    i = 0
    while i < len(html):
        if html[i] == "<":
            end = html.find(">", i)
            if end == -1:
                return False
            name = html[i + 1:end]
            if name.startswith("/"):
                if stack.is_empty() or stack.pop() != name[1:]:
                    return False
            else:
                stack.push(name)
            i = end
        i += 1
    return stack.is_empty()


assert has_matching_tags("<div><p>Hi</p></div>") is True
assert has_matching_tags("<b><i>text</b></i>") is False and has_matching_tags("<p>unclosed") is False


# ---- 35 Decode single-digit repeats ---------------------------------------------------------------------
# Approach: at "[" save (text so far, repeat count) on a stack and start fresh; at "]" repeat the inside
# and glue it after the saved text.
def decode_single_digit(code):
    stack = Stack()
    current, count = "", 0
    for char in code:
        if char.isdigit():
            count = int(char)
        elif char == "[":
            stack.push((current, count))
            current, count = "", 0
        elif char == "]":
            before, times = stack.pop()
            current = before + current * times
        else:
            current += char
    return current


assert decode_single_digit("3[a]2[bc]") == "aaabcbc" and decode_single_digit("2[a3[b]]") == "abbbabbb"
assert decode_single_digit("x2[y]z") == "xyyz"


# ---- 36 Remove the unmatched brackets -----------------------------------------------------------------
# Approach: pass 1 finds the bad positions (a ")" with nothing open, and the "(" still on the stack at the end).
# Pass 2 rebuilds the text without them.
def remove_unmatched_parentheses(text):
    stack = Stack()
    bad = set()
    for i, char in enumerate(text):
        if char == "(":
            stack.push(i)
        elif char == ")":
            if stack.is_empty():
                bad.add(i)
            else:
                stack.pop()
    bad.update(stack.items)
    return "".join(char for i, char in enumerate(text) if i not in bad)


assert remove_unmatched_parentheses("lee(t(c)o)de)") == "lee(t(c)o)de"
assert remove_unmatched_parentheses("a)b(c)d") == "ab(c)d" and remove_unmatched_parentheses("))((") == ""


# ---- 37 Which bracket breaks it ---------------------------------------------------------------------------
# Approach: keep the INDEXES of openers on the stack. A wrong closer is the error; if openers remain at the
# end, the earliest one (the bottom of the stack) is the error.
def first_bracket_error(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for i, char in enumerate(text):
        if char in "([{":
            stack.push(i)
        elif char in pairs:
            if stack.is_empty() or text[stack.pop()] != pairs[char]:
                return i
    return stack.items[0] if not stack.is_empty() else -1


assert first_bracket_error("{[()]}") == -1 and first_bracket_error("a(b[c)") == 5
assert first_bracket_error("(()") == 0 and first_bracket_error("())") == 2


# ---- 38 Calculator without parentheses -----------------------------------------------------------------
# Approach: a stack of terms to add. "+" pushes the number, "-" pushes it negated, "*" and "/" combine the
# number with the top term. The answer is the sum of the stack. Division truncates toward zero.
def calculate_simple(expression):
    terms = Stack()
    number, operator = 0, "+"
    text = expression + "+"  # a sentinel so the last number is flushed
    for char in text:
        if char.isdigit():
            number = number * 10 + int(char)
        elif char != " ":
            if operator == "+":
                terms.push(number)
            elif operator == "-":
                terms.push(-number)
            elif operator == "*":
                terms.push(terms.pop() * number)
            else:
                top = terms.pop()
                quotient = abs(top) // number
                terms.push(-quotient if top < 0 else quotient)
            operator, number = char, 0
    return sum(terms.items)


assert calculate_simple("3+2*2") == 7 and calculate_simple(" 3/2 ") == 1
assert calculate_simple(" 3+5 / 2 ") == 5 and calculate_simple("14-3/2") == 13 and calculate_simple("0-7/2") == -3


# ---- 39 Could this pop order happen -----------------------------------------------------------------------
# Approach: simulate. Push values in order; after each push, pop while the top is the next wanted value.
# It is possible exactly when the stack is empty at the end.
def is_possible_pop_order(push_order, pop_order):
    stack = Stack()
    wanted = 0
    for value in push_order:
        stack.push(value)
        while not stack.is_empty() and wanted < len(pop_order) and stack.peek() == pop_order[wanted]:
            stack.pop()
            wanted += 1
    return stack.is_empty()


assert is_possible_pop_order([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]) is True
assert is_possible_pop_order([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]) is False and is_possible_pop_order([], []) is True


# ---- 40 Count the slides of a front-top stack ---------------------------------------------------------
# Approach: only the COUNT matters. A push slides every stored item; a pop slides every remaining item.
def count_front_stack_slides(operations):
    stored = slides = 0
    for operation in operations:
        if operation == "push":
            slides += stored
            stored += 1
        elif stored > 0:
            stored -= 1
            slides += stored
    return slides


assert count_front_stack_slides(["push", "push", "push", "pop"]) == 5
assert count_front_stack_slides(["pop", "push", "pop"]) == 0


# ---- 41 Longest valid parentheses -----------------------------------------------------------------------
# Approach: a stack of positions with a base marker (the position just before the current valid stretch).
# "(" pushes its index. ")" pops; if nothing is left it becomes the new base, otherwise i - top is the length.
def longest_valid_parentheses(text):
    stack = Stack()
    stack.push(-1)
    best = 0
    for i, char in enumerate(text):
        if char == "(":
            stack.push(i)
        else:
            stack.pop()
            if stack.is_empty():
                stack.push(i)
            else:
                best = max(best, i - stack.peek())
    return best


assert longest_valid_parentheses("(()") == 2 and longest_valid_parentheses(")()())") == 4
assert longest_valid_parentheses("()(())") == 6 and longest_valid_parentheses("") == 0


# ---- 42 Decode nested repeats ----------------------------------------------------------------------------
# Approach: the same as 35, but counts can have several digits: count = count * 10 + digit.
def decode_nested(code):
    stack = Stack()
    current, count = "", 0
    for char in code:
        if char.isdigit():
            count = count * 10 + int(char)
        elif char == "[":
            stack.push((current, count))
            current, count = "", 0
        elif char == "]":
            before, times = stack.pop()
            current = before + current * times
        else:
            current += char
    return current


assert decode_nested("3[a2[c]]") == "accaccacc" and decode_nested("10[a]") == "a" * 10
assert decode_nested("2[ab]cd") == "ababcd" and decode_nested("0[a]b") == "b"


# ---- 43 Reverse inside each parentheses pair ----------------------------------------------------------
# Approach: at "(" save the text so far on a stack; at ")" reverse the inside and append it to the saved text.
def reverse_inside_parentheses(text):
    stack = Stack()
    current = []
    for char in text:
        if char == "(":
            stack.push(current)
            current = []
        elif char == ")":
            current = stack.pop() + current[::-1]
        else:
            current.append(char)
    return "".join(current)


assert reverse_inside_parentheses("(abcd)") == "dcba" and reverse_inside_parentheses("(u(love)i)") == "iloveu"
assert reverse_inside_parentheses("a(bc)d") == "acbd"


# ---- 44 Sort a stack with one extra stack ----------------------------------------------------------------
# Approach: keep the extra stack sorted with its LARGEST on top. Take an item x from the original; move the
# larger items from the extra stack back to make room; push x. At the end move everything back.
def sort_stack(stack):
    extra = Stack()
    while not stack.is_empty():
        x = stack.pop()
        while not extra.is_empty() and extra.peek() > x:
            stack.push(extra.pop())
        extra.push(x)
    while not extra.is_empty():
        stack.push(extra.pop())  # the largest goes first, so the smallest finishes on top


s = stack_of([3, 1, 4, 2])
sort_stack(s)
assert s.to_array() == [1, 2, 3, 4]
s = stack_of([5, 5, 1])
sort_stack(s)
assert s.to_array() == [1, 5, 5]
s = Stack()
sort_stack(s)
assert s.is_empty()


# ---- 45 Calculator with parentheses ---------------------------------------------------------------------
# Approach: keep result, sign and the number being read. At "(" the result so far and the sign in front of
# the group wait on a stack; at ")" restore them: result = saved_result + saved_sign * inside.
def calculate_with_parentheses(expression):
    stack = Stack()
    result, sign, number = 0, 1, 0
    for char in expression:
        if char.isdigit():
            number = number * 10 + int(char)
        elif char in "+-":
            result += sign * number
            number = 0
            sign = 1 if char == "+" else -1
        elif char == "(":
            stack.push((result, sign))
            result, sign = 0, 1
        elif char == ")":
            result += sign * number
            number = 0
            saved_result, saved_sign = stack.pop()
            result = saved_result + saved_sign * result
            sign = 1
    return result + sign * number


assert calculate_with_parentheses("10 - (2 + 3)") == 5 and calculate_with_parentheses("(1+(4+5+2)-3)+(6+8)") == 23
assert calculate_with_parentheses("-(2+3)") == -5 and calculate_with_parentheses("1-(5)") == -4


# ---- 46 Infix to postfix --------------------------------------------------------------------------------
# Approach: numbers go straight to the output. An operator first moves every operator on top with precedence
# at least as high to the output, then waits. "(" is pushed; ")" moves operators out until the "(".
def infix_to_postfix(expression):
    precedence = {"+": 1, "-": 1, "*": 2, "/": 2}
    output, stack = [], Stack()
    for token in expression.split():
        if token in precedence:
            while not stack.is_empty() and stack.peek() != "(" and precedence[stack.peek()] >= precedence[token]:
                output.append(stack.pop())
            stack.push(token)
        elif token == "(":
            stack.push(token)
        elif token == ")":
            while stack.peek() != "(":
                output.append(stack.pop())
            stack.pop()  # discard the "("
        else:
            output.append(token)
    while not stack.is_empty():
        output.append(stack.pop())
    return " ".join(output)


assert infix_to_postfix("3 + 4 * 2") == "3 4 2 * +" and infix_to_postfix("( 1 + 2 ) * 3") == "1 2 + 3 *"
assert infix_to_postfix("8 - 3 - 2") == "8 3 - 2 -" and infix_to_postfix("2 * ( 3 + 4 ) - 5") == "2 3 4 + * 5 -"


# ---- 47 Stack with increment ------------------------------------------------------------------------------
# Approach: be lazy. increment(k, v) records "v is owed to item k-1 and everything below it" in ONE slot.
# When an item is popped, the amount owed to it moves down to the item below it.
class IncrementStack:
    def __init__(self, max_size):
        self.max_size = max_size
        self.items = []
        self.pending = []

    def push(self, x):
        if len(self.items) >= self.max_size:
            return False
        self.items.append(x)
        self.pending.append(0)
        return True

    def pop(self):
        if not self.items:
            return None
        owed = self.pending.pop()
        value = self.items.pop() + owed
        if self.pending:
            self.pending[-1] += owed  # everything below is owed the same amount
        return value

    def increment(self, k, value):
        if self.items:
            self.pending[min(k, len(self.items)) - 1] += value


inc = IncrementStack(3)
assert [inc.push(1), inc.push(2), inc.push(3), inc.push(4)] == [True, True, True, False]
inc.increment(2, 100)
assert inc.pop() == 3 and inc.pop() == 102
inc.increment(5, 10)
assert inc.pop() == 111 and inc.pop() is None


# ---- 48 Two stacks in one array ----------------------------------------------------------------------------
# Approach: A grows from the left (top_a starts at -1), B from the right (top_b starts at capacity). The
# array is full when the two tops touch.
class TwoStacks:
    def __init__(self, capacity):
        self.slots = [None] * capacity
        self.top_a = -1
        self.top_b = capacity

    def _full(self):
        return self.top_a + 1 == self.top_b

    def push_a(self, value):
        if self._full():
            return False
        self.top_a += 1
        self.slots[self.top_a] = value
        return True

    def push_b(self, value):
        if self._full():
            return False
        self.top_b -= 1
        self.slots[self.top_b] = value
        return True

    def pop_a(self):
        if self.top_a < 0:
            return None
        value = self.slots[self.top_a]
        self.slots[self.top_a] = None
        self.top_a -= 1
        return value

    def pop_b(self):
        if self.top_b >= len(self.slots):
            return None
        value = self.slots[self.top_b]
        self.slots[self.top_b] = None
        self.top_b += 1
        return value

    def size_a(self):
        return self.top_a + 1

    def size_b(self):
        return len(self.slots) - self.top_b


two = TwoStacks(4)
assert [two.push_a(1), two.push_a(2), two.push_b(9), two.push_a(3)] == [True, True, True, True]
assert two.push_b(8) is False and two.pop_b() == 9 and two.push_b(8) is True
assert two.pop_a() == 3 and two.size_a() == 2 and two.size_b() == 1
assert TwoStacks(0).push_a(1) is False and TwoStacks(0).pop_b() is None


# ---- 49 Deep flatten without recursion -------------------------------------------------------------------
# Approach: a stack of items still to be processed. Pop one: a list is pushed back in reverse (so its first
# element is processed first); anything else goes to the output.
def flatten_deep(nested):
    stack = Stack()
    for item in reversed(nested):
        stack.push(item)
    flat = []
    while not stack.is_empty():
        item = stack.pop()
        if isinstance(item, list):
            for child in reversed(item):
                stack.push(child)
        else:
            flat.append(item)
    return flat


assert flatten_deep([1, [2, [3, [4]], 5]]) == [1, 2, 3, 4, 5] and flatten_deep([[], [[]], "a"]) == ["a"]
assert flatten_deep([]) == []
deep = []
for _ in range(20000):
    deep = [deep, 1]  # 20 000 levels deep: a recursive version would crash, this one does not
assert len(flatten_deep(deep)) == 20000


# ---- 50 Design a linked min stack ---------------------------------------------------------------------------
# Approach: every node stores the minimum of everything from itself down, fixed when it is created.
class MinNode:
    def __init__(self, value, min, next):
        self.value = value
        self.min = min
        self.next = next


class LinkedMinStack:
    def __init__(self):
        self.head = None
        self.count = 0

    def push(self, value):
        smallest = value if self.head is None else min(value, self.head.min)
        self.head = MinNode(value, smallest, self.head)
        self.count += 1

    def pop(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        self.count -= 1
        return node.value

    def peek(self):
        return self.head.value if self.head else None

    def get_min(self):
        return self.head.min if self.head else None

    def size(self):
        return self.count

    def is_empty(self):
        return self.head is None


lm = LinkedMinStack()
for n in (4, 2, 6, 2):
    lm.push(n)
assert lm.get_min() == 2 and lm.pop() == 2 and lm.get_min() == 2
assert lm.pop() == 6 and lm.pop() == 2 and lm.get_min() == 4 and lm.size() == 1
assert LinkedMinStack().get_min() is None and LinkedMinStack().pop() is None


print("OK")
