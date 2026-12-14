"""
DSA IN PYTHON 2: stacks, queues, monotonic stack, linked lists, LRU cache

Run it:   python3 02_stacks_queues_linked_lists.py

PYTHON GIVES YOU THESE FOR FREE
  stack  (last in, first out)   -> a plain list: append() and pop(), both O(1)
  queue  (first in, first out)  -> collections.deque: append() and popleft(), both O(1)
                                   (list.pop(0) is O(n), so never use a list as a queue)
A linked list is not built in, because a Python list is usually better. You still must be
able to build one, because interviews ask for it and trees and graphs use the same idea:
a node that holds a value and a reference to the next node.
"""
from collections import OrderedDict, deque


# ---- stack ------------------------------------------------------------------------------
def valid_parentheses(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack  # leftovers mean an unclosed bracket


def next_greater(nums):  # monotonic stack: for each item, the next bigger one to its right, O(n)
    result = [-1] * len(nums)
    stack = []  # indexes whose answer is still unknown; values are decreasing
    for i, n in enumerate(nums):
        while stack and nums[stack[-1]] < n:
            result[stack.pop()] = n
        stack.append(i)
    return result


def daily_temperatures(temps):  # days to wait for a warmer day (same stack idea)
    answer, stack = [0] * len(temps), []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


# ---- queue ------------------------------------------------------------------------------
def sliding_window_max(nums, k):  # deque keeps candidate indexes, biggest value at the front, O(n)
    dq, out = deque(), []
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] <= n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()  # front fell out of the window
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


# ---- linked list ------------------------------------------------------------------------
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next


def from_list(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def reverse_list(head):  # re-point each arrow backwards, O(n) time, O(1) space
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev


def has_cycle(head):  # Floyd: fast moves 2 steps, slow 1; they meet only if there is a loop
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def merge_sorted(a, b):  # a dummy head node removes the "empty list" special case
    dummy = tail = Node(0)
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def middle_node(head):  # slow/fast again: when fast hits the end, slow is in the middle
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow


# ---- LRU cache: hash map + ordering = O(1) get and put ----------------------------------
class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)  # mark as most recently used
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)  # evict the least recently used


def test_all():
    assert valid_parentheses("{[()]}") and not valid_parentheses("(]") and not valid_parentheses("((")
    assert next_greater([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]

    assert to_list(reverse_list(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse_list(None)) == []
    assert to_list(merge_sorted(from_list([1, 3, 5]), from_list([2, 4, 6, 8]))) == [1, 2, 3, 4, 5, 6, 8]
    assert middle_node(from_list([1, 2, 3, 4, 5])).val == 3
    loop = from_list([1, 2, 3])
    loop.next.next.next = loop  # make 3 point back to 1
    assert has_cycle(loop) and not has_cycle(from_list([1, 2, 3]))

    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    assert cache.get(1) == "a"
    cache.put(3, "c")  # evicts key 2, the least recently used
    assert cache.get(2) == -1 and cache.get(3) == "c" and cache.get(1) == "a"


EXERCISES = """
1. Min Stack: push, pop, top and get_min, all O(1).
2. Implement a queue using two stacks.
3. Evaluate a Reverse Polish Notation expression with a stack.
4. Remove the n-th node from the END of a linked list in one pass.
5. Find the node where two linked lists intersect.
6. Palindrome linked list (find the middle, reverse the second half, compare).
"""

if __name__ == "__main__":
    test_all()
    print("OK")
