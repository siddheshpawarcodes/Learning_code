"""
PYTHON SOLUTIONS: Linked Lists (all 50 practice problems)

JavaScript course, Phase 5, topic 3. The problems are in 05-data-structures/03-linked-lists/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (buildThreeNodeChain -> build_three_node_chain). null -> None,
undefined -> None, arrays -> lists, objects -> dicts (keys such as "head", "tail", "value", "hops" stay as written),
`throw new RangeError(...)` -> `raise IndexError(...)`, `===` on numbers and strings -> `==`.

A list IS its head node: an empty list is None. Every function that may change the first node RETURNS the new head, and the caller
must use the answer. Python's default recursion limit is about 1000 calls, so Problem 26 (recursive reverse) shows a loop version too for very long lists.
"""


def is_whole_number(value):
    """True for 3 and 3.0, False for 3.5, True/False, NaN, text, None (the JavaScript Number.isInteger idea)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and value.is_integer()


# ---- The kit: ListNode and two test helpers ---------------------------------------------------------------
class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def array_to_list(values):
    """Test helper: build a list from a Python list and return its head."""
    head = None
    tail = None
    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def list_to_array(head):
    """Test helper: read a list back into a Python list."""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def nodes_of(head):
    """Test helper: the node objects of a list, in order (to check that nodes are reused, not copied)."""
    nodes = []
    current = head
    while current is not None:
        nodes.append(current)
        current = current.next
    return nodes


# ---- 01 Link three nodes by hand -----------------------------------------------------------------------
# Approach: create the three nodes yourself and connect them with .next assignments (no loop, no list). The head IS the list, so return the first node.
def build_three_node_chain(first, second, third):
    node_one = ListNode(first)
    node_two = ListNode(second)
    node_three = ListNode(third)
    node_one.next = node_two
    node_two.next = node_three
    return node_one


chain = build_three_node_chain("a", "b", "c")
assert list_to_array(chain) == ["a", "b", "c"] and chain.next.next.next is None
same_values = build_three_node_chain(1, 1, 1)
assert list_to_array(same_values) == [1, 1, 1] and len({id(node) for node in nodes_of(same_values)}) == 3


# ---- 02 Peek at the head -----------------------------------------------------------------------------
# Approach: an empty list has no first node, so guard against None first (this guard protects every other list function). Test `head is None`, NOT
# `not head.value`: a stored 0 or '' is a real value and must still be returned.
def peek_head_value(head):
    if head is None:
        return None
    return head.value


assert peek_head_value(array_to_list([7, 8])) == 7 and peek_head_value(None) is None
assert peek_head_value(array_to_list([0])) == 0 and peek_head_value(array_to_list([""])) == ""


# ---- 03 Count the nodes ----------------------------------------------------------------------------
# Approach: a bare list does not know its length; you hold only the head. Walk from the head to the end, counting.
def count_nodes(head):
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


assert count_nodes(array_to_list([4, 8, 6])) == 3 and count_nodes(None) == 0 and count_nodes(array_to_list(list(range(1000)))) == 1000


# ---- 04 Sum the values -------------------------------------------------------------------------------
# Approach: the same walk as counting, but add each node's value to a running total. An empty list sums to 0.
def sum_node_values(head):
    total = 0
    current = head
    while current is not None:
        total += current.value
        current = current.next
    return total


assert sum_node_values(array_to_list([5, 10, -3])) == 12 and sum_node_values(None) == 0 and sum_node_values(array_to_list([0, 0])) == 0


# ---- 05 Print a list as a string ---------------------------------------------------------------------
# Approach: collect each value's text, then join with ' -> ' and finish with the final 'null' (an empty list is just 'null'). Python's str(2.0) is
# '2.0' where JavaScript prints 2, so whole-number floats are shown without the .0.
def list_to_string(head):
    pieces = []
    current = head
    while current is not None:
        value = current.value
        pieces.append(str(int(value)) if isinstance(value, float) and value.is_integer() else str(value))
        current = current.next
    pieces.append("null")
    return " -> ".join(pieces)


assert list_to_string(array_to_list([1, 2, 3])) == "1 -> 2 -> 3 -> null" and list_to_string(None) == "null" and list_to_string(array_to_list(["a"])) == "a -> null"


# ---- 06 Value of the last node ----------------------------------------------------------------------
# Approach: a list has no length - 1 shortcut. Walk until the node whose next is None and return its value; an empty list gives None.
def last_node_value(head):
    if head is None:
        return None
    current = head
    while current.next is not None:
        current = current.next
    return current.value


assert last_node_value(array_to_list([3, 9, 4])) == 4 and last_node_value(None) is None and last_node_value(array_to_list([5])) == 5


# ---- 07 Search for a value --------------------------------------------------------------------------
# Approach: walk the list; the moment a node holds the target return True (no reason to keep walking); reaching the end means False.
def contains_value(head, target):
    current = head
    while current is not None:
        if current.value == target:
            return True
        current = current.next
    return False


assert contains_value(array_to_list([4, 8, 6]), 8) is True and contains_value(array_to_list([4, 8, 6]), 5) is False and contains_value(None, 1) is False


# ---- 08 Prepend a value -----------------------------------------------------------------------------
# Approach: the operation a linked list does best: nothing needs to move. Make a new node whose next is the old head and return it as the new head.
def prepend_value(head, value):
    return ListNode(value, head)


old_head = array_to_list([2, 3])
prepended = prepend_value(old_head, 1)
assert list_to_array(prepended) == [1, 2, 3] and prepended.next is old_head and list_to_array(prepend_value(None, 5)) == [5]


# ---- 09 Append a value ------------------------------------------------------------------------------
# Approach: without a tail pointer, find the last node by walking, then attach the new node after it. An empty list is the special case: the new
# node itself becomes the head. The head is unchanged otherwise.
def append_value(head, value):
    node = ListNode(value)
    if head is None:
        return node
    current = head
    while current.next is not None:
        current = current.next
    current.next = node
    return head


two = array_to_list([1, 2])
assert append_value(two, 3) is two and list_to_array(two) == [1, 2, 3] and list_to_array(append_value(None, 9)) == [9]


# ---- 10 Read the value at an index -------------------------------------------------------------------
# Approach: a list has no list[index]: follow `index` arrows from the head. A negative index or a walk that falls off the end gives None.
def value_at_index(head, index):
    if index < 0:
        return None
    current = head
    for _ in range(index):
        if current is None:
            return None
        current = current.next
    return current.value if current is not None else None


ten_twenty = array_to_list([10, 20, 30])
assert value_at_index(ten_twenty, 1) == 20 and value_at_index(ten_twenty, 3) is None and value_at_index(ten_twenty, -1) is None and value_at_index(ten_twenty, 0) == 10 and value_at_index(None, 0) is None


# ---- 11 Index of the last match ----------------------------------------------------------------------
# Approach: a singly list cannot be walked backwards, so look at EVERY node and remember the index of the most recent match.
def last_index_of_value(head, target):
    last = -1
    index = 0
    current = head
    while current is not None:
        if current.value == target:
            last = index
        index += 1
        current = current.next
    return last


assert last_index_of_value(array_to_list([5, 2, 5, 7]), 5) == 2 and last_index_of_value(array_to_list([5, 2, 5, 7]), 9) == -1 and last_index_of_value(None, 1) == -1


# ---- 12 Split a list at an index ---------------------------------------------------------------------
# Approach: no new nodes: cut ONE arrow. Walk to the first_count-th node (or the last node, if the list is shorter), remember the node after it as the second
# head, and set its next to None. first_count 0 means the first list is empty and the second is everything.
def split_at_index(head, first_count):
    if first_count <= 0 or head is None:
        return [None, head]
    cut = head
    steps = 1
    while steps < first_count and cut.next is not None:
        cut = cut.next
        steps += 1
    second_head = cut.next
    cut.next = None
    return [head, second_head]


first_half, second_half = split_at_index(array_to_list([1, 2, 3, 4]), 2)
assert list_to_array(first_half) == [1, 2] and list_to_array(second_half) == [3, 4]
first_half, second_half = split_at_index(array_to_list([1, 2]), 5)
assert list_to_array(first_half) == [1, 2] and second_half is None
first_half, second_half = split_at_index(array_to_list([1, 2]), 0)
assert first_half is None and list_to_array(second_half) == [1, 2] and split_at_index(None, 3) == [None, None]
first_half, second_half = split_at_index(array_to_list([1, 2]), 2)
assert list_to_array(first_half) == [1, 2] and second_half is None


# ---- 13 Binary list to number -------------------------------------------------------------------------
# Approach: a binary number grows by doubling and adding the next digit, so the length is not needed in advance: number = number * 2 + digit for each node,
# most significant digit first. An empty list is 0.
def binary_list_to_number(head):
    number = 0
    current = head
    while current is not None:
        number = number * 2 + current.value
        current = current.next
    return number


assert binary_list_to_number(array_to_list([1, 0, 1])) == 5 and binary_list_to_number(None) == 0 and binary_list_to_number(array_to_list([1] * 30)) == 2 ** 30 - 1


# ---- 14 Remove the first node ---------------------------------------------------------------------------
# Approach: removing the front needs no walking and no shifting: the answer is head.next. An empty list stays empty.
def remove_first_node(head):
    if head is None:
        return None
    return head.next


assert list_to_array(remove_first_node(array_to_list([1, 2, 3]))) == [2, 3] and remove_first_node(array_to_list([7])) is None and remove_first_node(None) is None


# ---- 15 Remove the last node ----------------------------------------------------------------------------
# Approach: to delete the last node you must change the next of the node BEFORE it, so stop one node early (when current.next.next is None). A list with
# zero or one node becomes empty.
def remove_last_node(head):
    if head is None or head.next is None:
        return None
    current = head
    while current.next.next is not None:
        current = current.next
    current.next = None
    return head


assert list_to_array(remove_last_node(array_to_list([1, 2, 3]))) == [1, 2] and remove_last_node(array_to_list([8])) is None and remove_last_node(None) is None
assert list_to_array(remove_last_node(array_to_list([1, 2]))) == [1]


# ---- 16 Build a list in reverse order ---------------------------------------------------------------------
# Approach: adding at the front is cheap for a list, so read the values from left to right and PREPEND each one: the list comes out reversed as a by-product,
# with no reverse() and no walking to the end each time.
def build_reversed_list(values):
    head = None
    for value in values:
        head = ListNode(value, head)
    return head


assert list_to_array(build_reversed_list([1, 2, 3])) == [3, 2, 1] and build_reversed_list([]) is None and list_to_array(build_reversed_list([5])) == [5]


# ---- 17 Copy a list ----------------------------------------------------------------------------------
# Approach: `copy = head` copies nothing, both names point at the same first node. Walk the original and build NEW nodes with the same values, keeping a tail
# pointer so each new node is attached in O(1). The original is not changed and no original node is reused.
def copy_list(head):
    copy_head = None
    copy_tail = None
    current = head
    while current is not None:
        node = ListNode(current.value)
        if copy_head is None:
            copy_head = node
        else:
            copy_tail.next = node
        copy_tail = node
        current = current.next
    return copy_head


original = array_to_list([1, 2, 3])
copied = copy_list(original)
assert list_to_array(copied) == [1, 2, 3] and not set(map(id, nodes_of(copied))) & set(map(id, nodes_of(original))) and copy_list(None) is None
copied.value = 99
assert list_to_array(original) == [1, 2, 3]


# ---- 18 Insert after a given node -------------------------------------------------------------------------
# Approach: you are standing at the right place, so no walking: O(1), which an array cannot match. Order matters: first point the new node at what follows
# `node` (so the rest of the list stays connected), THEN point `node` at the new node. Return the new node.
def insert_after_node(node, value):
    new_node = ListNode(value, node.next)
    node.next = new_node
    return new_node


insert_list = array_to_list([10, 20, 30])
fifteen = insert_after_node(insert_list, 15)
assert list_to_array(insert_list) == [10, 15, 20, 30] and fifteen.value == 15
last_node = insert_list.next.next.next
insert_after_node(last_node, 40)
assert list_to_array(insert_list) == [10, 15, 20, 30, 40]


# ---- 19 Remove after a given node ---------------------------------------------------------------------
# Approach: if `node` is the last node there is nothing after it: return None and change nothing. Otherwise bypass the next node (node.next = removed.next),
# detach the removed node (its next becomes None so it no longer leads back into the list) and return its value.
def remove_after_node(node):
    removed = node.next
    if removed is None:
        return None
    node.next = removed.next
    removed.next = None
    return removed.value


remove_list = array_to_list([10, 20, 30])
assert remove_after_node(remove_list) == 20 and list_to_array(remove_list) == [10, 30]
assert remove_after_node(remove_list.next) is None and list_to_array(remove_list) == [10, 30]


# ---- 20 Compare two lists ----------------------------------------------------------------------------
# Approach: walk both lists side by side. They differ if some pair of values differs, or if one list ends before the other. Two empty lists are equal. Compare
# VALUES, not the nodes themselves.
def lists_hold_same_values(head_a, head_b):
    a = head_a
    b = head_b
    while a is not None and b is not None:
        if a.value != b.value:
            return False
        a = a.next
        b = b.next
    return a is None and b is None


assert lists_hold_same_values(array_to_list([1, 2, 3]), array_to_list([1, 2, 3])) is True and lists_hold_same_values(array_to_list([1, 2, 3]), array_to_list([1, 2])) is False
assert lists_hold_same_values(None, None) is True and lists_hold_same_values(None, array_to_list([1])) is False and lists_hold_same_values(array_to_list([1, 2]), array_to_list([1, 3])) is False


# ---- 21 Insert at an index ---------------------------------------------------------------------------
# Approach: index 0 changes the head. Any other index: walk to the node at index - 1 (it must exist), then link the new node in (point the new node at what
# follows first). Valid indexes run from 0 up to and including the length (the length appends); anything else is the caller's mistake: raise.
def insert_at_index(head, index, value):
    if not is_whole_number(index) or index < 0:
        raise IndexError("index " + str(index) + " is outside 0..length")
    if index == 0:
        return ListNode(value, head)
    previous = head
    for _ in range(int(index) - 1):
        if previous is None:
            raise IndexError("index " + str(index) + " is outside 0..length")
        previous = previous.next
    if previous is None:
        raise IndexError("index " + str(index) + " is outside 0..length")
    previous.next = ListNode(value, previous.next)
    return head


assert list_to_array(insert_at_index(array_to_list([1, 2, 3]), 1, 9)) == [1, 9, 2, 3] and list_to_array(insert_at_index(array_to_list([1, 2, 3]), 0, 9)) == [9, 1, 2, 3]
assert list_to_array(insert_at_index(array_to_list([1, 2, 3]), 3, 9)) == [1, 2, 3, 9] and list_to_array(insert_at_index(None, 0, 4)) == [4]
for bad_head, bad_index in ((array_to_list([1, 2]), 5), (array_to_list([1, 2]), -1), (None, 1), (array_to_list([1, 2]), 3)):
    try:
        insert_at_index(bad_head, bad_index, 0)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 22 Delete the first match -------------------------------------------------------------------------
# Approach: if the head matches, the answer is head.next (a different head). Otherwise walk with a `previous` pointer; on the first match bypass the node
# (previous.next = current.next) and stop. No match: the list is unchanged. Only the first match is removed.
def delete_first_match(head, target):
    if head is None:
        return None
    if head.value == target:
        return head.next
    previous = head
    while previous.next is not None:
        if previous.next.value == target:
            previous.next = previous.next.next
            return head
        previous = previous.next
    return head


assert list_to_array(delete_first_match(array_to_list([4, 7, 7, 9]), 7)) == [4, 7, 9] and list_to_array(delete_first_match(array_to_list([4, 7]), 4)) == [7]
assert list_to_array(delete_first_match(array_to_list([4, 7]), 5)) == [4, 7] and delete_first_match(None, 1) is None and delete_first_match(array_to_list([1]), 1) is None and list_to_array(delete_first_match(array_to_list([4, 7]), 7)) == [4]


# ---- 23 Delete at an index ---------------------------------------------------------------------------
# Approach: index 0 returns a new head (head.next). Otherwise walk to the node at index - 1 and make sure the node AFTER it exists (that is the one deleted),
# then bypass it. A negative index, or one not smaller than the length (including every index of an empty list), has no such node: raise.
def delete_at_index(head, index):
    if not is_whole_number(index) or index < 0 or head is None:
        raise IndexError("index " + str(index) + " is outside 0..length-1")
    if index == 0:
        return head.next
    previous = head
    for _ in range(int(index) - 1):
        previous = previous.next
        if previous is None:
            raise IndexError("index " + str(index) + " is outside 0..length-1")
    if previous.next is None:
        raise IndexError("index " + str(index) + " is outside 0..length-1")
    previous.next = previous.next.next
    return head


assert list_to_array(delete_at_index(array_to_list([1, 2, 3]), 1)) == [1, 3] and list_to_array(delete_at_index(array_to_list([1, 2, 3]), 0)) == [2, 3] and list_to_array(delete_at_index(array_to_list([1, 2, 3]), 2)) == [1, 2]
for bad_head, bad_index in ((array_to_list([1, 2, 3]), 3), (array_to_list([1, 2, 3]), -1), (None, 0), (array_to_list([1]), 1), (array_to_list([1, 2]), 5)):
    try:
        delete_at_index(bad_head, bad_index)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 24 Fix the lost tail ----------------------------------------------------------------------------
# Approach: the colleague's version pointed the matching node at the new node FIRST, which throws away the only reference to the rest of the list
# (`1 -> 2 -> 9` and the 3 is lost). The order of the arrow changes matters: first make the new node point at what follows the match
# (ListNode(new_value, node.next)), only THEN point the match at the new node. If the target is missing the list is unchanged.
def insert_after_value(head, target, new_value):
    current = head
    while current is not None:
        if current.value == target:
            current.next = ListNode(new_value, current.next)  # the new node takes over the rest BEFORE we redirect current
            return head
        current = current.next
    return head


assert list_to_array(insert_after_value(array_to_list([1, 2, 3]), 2, 9)) == [1, 2, 9, 3] and list_to_array(insert_after_value(array_to_list([1, 2, 3]), 7, 9)) == [1, 2, 3]
assert list_to_array(insert_after_value(array_to_list([1, 2, 3]), 3, 9)) == [1, 2, 3, 9] and insert_after_value(None, 1, 2) is None and list_to_array(insert_after_value(array_to_list([2, 2]), 2, 9)) == [2, 9, 2]


# ---- 25 Remove odd values with a dummy head -----------------------------------------------------------------
# Approach: an odd head and several odd nodes in a row are the difficult cases. A DUMMY head (a throwaway node in front of the real head) makes the first node
# like any other: keep a `previous` pointer starting at the dummy; if the next node is odd, bypass it (and do NOT advance previous: the new next may be odd too),
# otherwise advance. Return dummy.next. In Python `-3 % 2` is 1 (JavaScript gives -1), and either way "not 0" means odd.
def remove_odd_values(head):
    dummy = ListNode(None, head)
    previous = dummy
    while previous.next is not None:
        if previous.next.value % 2 != 0:
            previous.next = previous.next.next
        else:
            previous = previous.next
    return dummy.next


assert list_to_array(remove_odd_values(array_to_list([1, 2, 3, 5, 6, 7]))) == [2, 6] and remove_odd_values(array_to_list([1, 3, 5])) is None and remove_odd_values(None) is None
assert list_to_array(remove_odd_values(array_to_list([-3, -2, 0, 4, -1]))) == [-2, 0, 4] and list_to_array(remove_odd_values(array_to_list([2, 4]))) == [2, 4]

# ---- 26 Reverse a list recursively ------------------------------------------------------------------------
# Approach: in place, no new nodes, only arrows turned around. Base case: an empty list or a single node is already reversed. Otherwise assume the recursive call
# correctly reverses everything AFTER the head (it returns the new head, the old last node); the old head.next is now the TAIL of that reversed part, so make it
# point back at the head (head.next.next = head) and cut the head's own arrow (head.next = None). Python allows about 1000 nested calls by default, so the loop
# version below is what you use for long lists.
def reverse_list_recursively(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursively(head.next)
    head.next.next = head
    head.next = None
    return new_head


def reverse_list_iteratively(head):
    """The loop version (the lesson's Example 4): the same arrows turned round, with no recursion limit."""
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


assert list_to_array(reverse_list_recursively(array_to_list([1, 2, 3, 4]))) == [4, 3, 2, 1] and reverse_list_recursively(None) is None and list_to_array(reverse_list_recursively(array_to_list([7]))) == [7]
reversal_nodes = nodes_of(array_to_list(list(range(300))))
reversed_head = reverse_list_recursively(reversal_nodes[0])
assert reversed_head is reversal_nodes[-1] and list_to_array(reversed_head) == list(range(299, -1, -1)) and reversal_nodes[0].next is None
assert list_to_array(reverse_list_iteratively(array_to_list(list(range(5000))))) == list(range(4999, -1, -1))


# ---- 27 Middle node by counting ------------------------------------------------------------------------
# Approach: a list has no length property, so count the nodes first, then walk count // 2 steps from the head. For an even length this lands on the SECOND of the
# two middle nodes (as the problem asks). The answer is the node itself, so the caller can read the list from there onward.
def middle_node_by_counting(head):
    if head is None:
        return None
    count = count_nodes(head)
    middle = head
    for _ in range(count // 2):
        middle = middle.next
    return middle


assert list_to_array(middle_node_by_counting(array_to_list([1, 2, 3, 4, 5]))) == [3, 4, 5] and list_to_array(middle_node_by_counting(array_to_list([1, 2, 3, 4]))) == [3, 4]
assert middle_node_by_counting(None) is None and middle_node_by_counting(array_to_list([9])).value == 9 and middle_node_by_counting(array_to_list([1, 2])).value == 2


# ---- 28 Nth node from the end ---------------------------------------------------------------------------
# Approach: a singly list cannot be walked backwards, so find the length and convert: the node n from the end is at index length - n from the start (n = 1 is the
# last node). n below 1 or larger than the length gives None.
def nth_node_from_end(head, n):
    length = count_nodes(head)
    if n < 1 or n > length:
        return None
    current = head
    for _ in range(length - n):
        current = current.next
    return current.value


ten_to_forty = array_to_list([10, 20, 30, 40])
assert nth_node_from_end(ten_to_forty, 2) == 30 and nth_node_from_end(ten_to_forty, 5) is None and nth_node_from_end(ten_to_forty, 1) == 40 and nth_node_from_end(ten_to_forty, 4) == 10
assert nth_node_from_end(ten_to_forty, 0) is None and nth_node_from_end(ten_to_forty, -3) is None and nth_node_from_end(None, 1) is None


# ---- 29 Palindrome via array copy -------------------------------------------------------------------------
# Approach: a singly list cannot be read backwards, but a Python list can be indexed from either end. Copy the values into a list first, then compare
# values[i] with values[n - 1 - i] working inward. An empty list and a one-node list are palindromes.
def is_palindrome_list(head):
    values = list_to_array(head)
    left = 0
    right = len(values) - 1
    while left < right:
        if values[left] != values[right]:
            return False
        left += 1
        right -= 1
    return True


assert is_palindrome_list(array_to_list([1, 2, 3, 2, 1])) is True and is_palindrome_list(array_to_list([1, 2, 3])) is False and is_palindrome_list(None) is True
assert is_palindrome_list(array_to_list([5])) is True and is_palindrome_list(array_to_list([1, 2, 2, 1])) is True and is_palindrome_list(array_to_list([1, 2])) is False


# ---- 30 Build a doubly linked list ---------------------------------------------------------------------------
# Approach: in a doubly linked list every node also points BACK at the node before it. Build it from the list of values: for each new node set
# new.prev = tail and tail.next = new, then move the tail. Return both ends as {"head", "tail"}: with a tail you can also walk backwards from the end. The first node's
# prev and the last node's next stay None.
class DoublyNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


def build_doubly_list(values):
    head = None
    tail = None
    for value in values:
        node = DoublyNode(value)
        if head is None:
            head = node
        else:
            node.prev = tail
            tail.next = node
        tail = node
    return {"head": head, "tail": tail}


def doubly_forwards(head):
    """Test helper: values from the head following next."""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def doubly_backwards(tail):
    """Test helper: values from the tail following prev."""
    values = []
    current = tail
    while current is not None:
        values.append(current.value)
        current = current.prev
    return values


doubly = build_doubly_list([1, 2, 3])
assert doubly["head"].value == 1 and doubly["tail"].value == 3 and doubly_forwards(doubly["head"]) == [1, 2, 3] and doubly_backwards(doubly["tail"]) == [3, 2, 1]
assert doubly["head"].prev is None and doubly["tail"].next is None and build_doubly_list([]) == {"head": None, "tail": None}


# ---- 31 Merge two sorted lists ---------------------------------------------------------------------------
# Approach: relink the EXISTING nodes (create none). A dummy head and a `tail` pointer mean the first node needs no special case. While both lists have nodes, take the
# smaller front node (on a tie take from A) and append it to the tail; when one list runs out, attach the rest of the other in one step. Return dummy.next.
def merge_sorted_lists(head_a, head_b):
    dummy = ListNode(None)
    tail = dummy
    a = head_a
    b = head_b
    while a is not None and b is not None:
        if b.value < a.value:
            tail.next = b
            b = b.next
        else:
            tail.next = a
            a = a.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


odds = array_to_list([1, 3, 5])
evens = array_to_list([2, 4, 6])
before_nodes = nodes_of(odds) + nodes_of(evens)
merged_list = merge_sorted_lists(odds, evens)
assert list_to_array(merged_list) == [1, 2, 3, 4, 5, 6] and {id(node) for node in nodes_of(merged_list)} == {id(node) for node in before_nodes}
assert list_to_array(merge_sorted_lists(array_to_list([1, 2]), None)) == [1, 2] and list_to_array(merge_sorted_lists(None, array_to_list([1, 2]))) == [1, 2] and merge_sorted_lists(None, None) is None
tie_a = array_to_list([1, 1])
tie_b = array_to_list([1])
tie_result = merge_sorted_lists(tie_a, tie_b)
assert tie_result is tie_a and tie_result.next is tie_a.next and tie_result.next.next is tie_b  # equal values: A first


# ---- 32 Remove duplicates from a sorted list ------------------------------------------------------------------
# Approach: in a sorted list equal values sit next to each other. Walk with `current`; while the next node has the same value bypass it, otherwise move on.
# The first node of every run is kept, so the head never changes.
def remove_sorted_duplicates(head):
    current = head
    while current is not None and current.next is not None:
        if current.next.value == current.value:
            current.next = current.next.next
        else:
            current = current.next
    return head


assert list_to_array(remove_sorted_duplicates(array_to_list([1, 1, 2, 3, 3, 3]))) == [1, 2, 3] and list_to_array(remove_sorted_duplicates(array_to_list([4, 4, 4]))) == [4]
assert remove_sorted_duplicates(None) is None and list_to_array(remove_sorted_duplicates(array_to_list([1, 2, 3]))) == [1, 2, 3]


# ---- 33 Remove the Nth node from the end -----------------------------------------------------------------
# Approach: count the length, work out the index from the start (length - n), walk to the node BEFORE it, and bypass it. A dummy head means removing the head (index 0)
# is the same code as any other. Return dummy.next.
def remove_nth_from_end(head, n):
    dummy = ListNode(None, head)
    length = count_nodes(head)
    previous = dummy
    for _ in range(length - n):
        previous = previous.next
    previous.next = previous.next.next
    return dummy.next


assert list_to_array(remove_nth_from_end(array_to_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5] and list_to_array(remove_nth_from_end(array_to_list([1, 2]), 2)) == [2]
assert remove_nth_from_end(array_to_list([1]), 1) is None and list_to_array(remove_nth_from_end(array_to_list([1, 2, 3]), 1)) == [1, 2]


# ---- 34 Partition around a pivot ---------------------------------------------------------------------
# Approach: relink the existing nodes into two chains built with two dummy heads: "small" (value < pivot) and "big" (value >= pivot), appending each node to the matching
# tail so the original relative order is kept. Then join them. Watch the last node of the big chain: it may still point into the old list, so set its next to None.
def partition_around_pivot(head, pivot):
    small_dummy = ListNode(None)
    big_dummy = ListNode(None)
    small_tail = small_dummy
    big_tail = big_dummy
    current = head
    while current is not None:
        if current.value < pivot:
            small_tail.next = current
            small_tail = current
        else:
            big_tail.next = current
            big_tail = current
        current = current.next
    big_tail.next = None
    small_tail.next = big_dummy.next
    return small_dummy.next


assert list_to_array(partition_around_pivot(array_to_list([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5] and list_to_array(partition_around_pivot(array_to_list([1, 2]), 5)) == [1, 2]
assert list_to_array(partition_around_pivot(array_to_list([5, 6]), 1)) == [5, 6] and partition_around_pivot(None, 3) is None and list_to_array(partition_around_pivot(array_to_list([3, 1, 3]), 3)) == [1, 3, 3]


# ---- 35 Add two numbers stored backwards ------------------------------------------------------------------
# Approach: the digits are in REVERSE order (the head is the ones digit), which is exactly the order school addition works in. Add digit by digit with a carry:
# total = digit_a + digit_b + carry; the new digit is total % 10 and the carry is total // 10. Keep going while either list has digits OR a carry is left (the sum can
# be one digit longer). Build a NEW list with a dummy head and a tail pointer.
def add_digit_lists(head_a, head_b):
    dummy = ListNode(None)
    tail = dummy
    a = head_a
    b = head_b
    carry = 0
    while a is not None or b is not None or carry > 0:
        total = carry
        if a is not None:
            total += a.value
            a = a.next
        if b is not None:
            total += b.value
            b = b.next
        tail.next = ListNode(total % 10)
        tail = tail.next
        carry = total // 10
    return dummy.next


assert list_to_array(add_digit_lists(array_to_list([2, 4, 3]), array_to_list([5, 6, 4]))) == [7, 0, 8] and list_to_array(add_digit_lists(array_to_list([9, 9]), array_to_list([1]))) == [0, 0, 1]
assert list_to_array(add_digit_lists(array_to_list([0]), array_to_list([0]))) == [0] and list_to_array(add_digit_lists(array_to_list([5]), array_to_list([5]))) == [0, 1] and list_to_array(add_digit_lists(array_to_list([1, 2, 3]), array_to_list([9]))) == [0, 3, 3]


# ---- 36 Rotate a list to the right ------------------------------------------------------------------------
# Approach: rotating right by k moves the last k nodes to the front. Find the length n and the tail; k may exceed the length, so use k % n (0 means nothing changes).
# Join the old tail to the old head (a circle), walk to the node at index n - k - 1 (the NEW tail), take the node after it as the new head and cut the circle.
def rotate_list_right(head, k):
    if head is None or head.next is None:
        return head
    length = 1
    tail = head
    while tail.next is not None:
        tail = tail.next
        length += 1
    k = k % length
    if k == 0:
        return head
    tail.next = head
    new_tail = head
    for _ in range(length - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head


assert list_to_array(rotate_list_right(array_to_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3] and list_to_array(rotate_list_right(array_to_list([1, 2, 3]), 4)) == [3, 1, 2]
assert list_to_array(rotate_list_right(array_to_list([1, 2, 3]), 3)) == [1, 2, 3] and list_to_array(rotate_list_right(array_to_list([1, 2, 3]), 0)) == [1, 2, 3] and rotate_list_right(None, 5) is None
assert list_to_array(rotate_list_right(array_to_list([1, 2]), 10 ** 9 + 1)) == [2, 1] and list_to_array(rotate_list_right(array_to_list([7]), 3)) == [7]


# ---- 37 Swap nodes in pairs -------------------------------------------------------------------------
# Approach: swap the NODES, not their values (the node objects are reused). With a dummy head, `previous` stands before each pair: take first = previous.next and
# second = first.next, then rewire three arrows (previous -> second, first -> what follows the pair, second -> first) and step `previous` to first. A leftover odd
# node at the end stays where it is.
def swap_node_pairs(head):
    dummy = ListNode(None, head)
    previous = dummy
    while previous.next is not None and previous.next.next is not None:
        first = previous.next
        second = first.next
        first.next = second.next
        second.next = first
        previous.next = second
        previous = first
    return dummy.next


assert list_to_array(swap_node_pairs(array_to_list([1, 2, 3, 4]))) == [2, 1, 4, 3] and list_to_array(swap_node_pairs(array_to_list([1, 2, 3]))) == [2, 1, 3]
assert swap_node_pairs(None) is None and list_to_array(swap_node_pairs(array_to_list([1]))) == [1] and list_to_array(swap_node_pairs(array_to_list([1, 2]))) == [2, 1]
pair_list = array_to_list([1, 2, 3, 4])
pair_nodes = nodes_of(pair_list)
swapped = swap_node_pairs(pair_list)
assert swapped is pair_nodes[1] and [node.value for node in pair_nodes] == [1, 2, 3, 4]  # values untouched, the same node objects


# ---- 38 A list class with a tail pointer -------------------------------------------------------------------
# Approach: the class remembers head, tail and size, so append and prepend take O(1) steps (no walking). remove_last must find the node BEFORE the tail, so it walks
# (a singly list cannot do better). reverse turns every arrow round in place and swaps the roles of head and tail. After EVERY operation, including the one that
# empties the list, size, head, tail and the final None arrow must agree.
class TailedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        node = ListNode(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def prepend(self, value):
        node = ListNode(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def remove_last(self):
        if self.head is None:
            return None
        removed = self.tail.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
        else:
            previous = self.head
            while previous.next is not self.tail:
                previous = previous.next
            previous.next = None
            self.tail = previous
        self.size -= 1
        return removed

    def reverse(self):
        previous = None
        current = self.head
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        self.head, self.tail = self.tail, self.head

    def to_array(self):
        return list_to_array(self.head)


tailed = TailedList()
tailed.append(1)
tailed.append(2)
tailed.prepend(0)
assert tailed.to_array() == [0, 1, 2] and tailed.size == 3 and tailed.tail.value == 2 and tailed.tail.next is None
tailed.reverse()
assert tailed.to_array() == [2, 1, 0] and tailed.head.value == 2 and tailed.tail.value == 0 and tailed.tail.next is None
tailed.append(7)
assert tailed.to_array() == [2, 1, 0, 7] and tailed.remove_last() == 7 and tailed.remove_last() == 0 and tailed.to_array() == [2, 1] and tailed.size == 2
single = TailedList()
single.append(1)
assert single.remove_last() == 1 and single.remove_last() is None and single.head is None and single.tail is None and single.size == 0
single.append(9)
assert single.to_array() == [9] and single.head is single.tail
empty_reverse = TailedList()
empty_reverse.reverse()
assert empty_reverse.head is None and empty_reverse.tail is None and empty_reverse.prepend(4) is None and empty_reverse.tail.value == 4


# ---- 39 Unlink a node from a doubly linked list --------------------------------------------------------------
# Approach: a doubly node knows its own neighbours, so remove it WITHOUT walking: link prev to next and next back to prev. If the node had no prev it was the head, so
# the list's head becomes its next; if it had no next it was the tail, so the list's tail becomes its prev. Clear the removed node's arrows and return its value. (A
# singly list cannot do this in O(1), because it cannot reach the node before.)
def unlink_doubly_node(list_, node):
    before = node.prev
    after = node.next
    if before is None:
        list_["head"] = after
    else:
        before.next = after
    if after is None:
        list_["tail"] = before
    else:
        after.prev = before
    node.prev = None
    node.next = None
    return node.value


unlink_list = build_doubly_list([1, 2, 3])
assert unlink_doubly_node(unlink_list, unlink_list["head"].next) == 2 and doubly_forwards(unlink_list["head"]) == [1, 3] and doubly_backwards(unlink_list["tail"]) == [3, 1]
assert unlink_doubly_node(unlink_list, unlink_list["head"]) == 1 and unlink_list["head"].value == 3 and unlink_list["head"].prev is None and unlink_list["tail"].value == 3
only = build_doubly_list([5])
assert unlink_doubly_node(only, only["head"]) == 5 and only == {"head": None, "tail": None}
tail_list = build_doubly_list([1, 2, 3])
assert unlink_doubly_node(tail_list, tail_list["tail"]) == 3 and tail_list["tail"].value == 2 and tail_list["tail"].next is None and doubly_forwards(tail_list["head"]) == [1, 2]


# ---- 40 The hidden quadratic of index loops ---------------------------------------------------------------
# Approach: reading index i with value_at_index starts again at the head, so it costs i arrow-follows; an index loop over n nodes costs 0 + 1 + ... + (n - 1) hops in
# total (quadratic). Walking the list once costs n - 1 hops. Count both by really following the arrows (the length is counted first, without counting those moves).
def compare_reading_strategies(head):
    length = count_nodes(head)
    total = 0
    indexed_hops = 0
    for index in range(length):
        current = head
        for _ in range(index):
            current = current.next
            indexed_hops += 1
        total += current.value
    walking_hops = 0
    current = head
    while current is not None and current.next is not None:
        current = current.next
        walking_hops += 1
    return {"sum": total, "indexedHops": indexed_hops, "walkingHops": walking_hops}


assert compare_reading_strategies(array_to_list([4, 8, 6])) == {"sum": 18, "indexedHops": 3, "walkingHops": 2} and compare_reading_strategies(None) == {"sum": 0, "indexedHops": 0, "walkingHops": 0}
assert compare_reading_strategies(array_to_list([5])) == {"sum": 5, "indexedHops": 0, "walkingHops": 0} and compare_reading_strategies(array_to_list(list(range(100))))["indexedHops"] == 100 * 99 // 2


# ---- 41 Reverse a sublist --------------------------------------------------------------------------
# Approach: a dummy head makes left = 1 work like any other position. Walk `before` to the node just before position left; the first node of the section (`current`)
# stays in place while each following node of the section is moved to the front of the section (right - left times): every move is four arrow changes, so the section
# ends up reversed and still connected to the nodes on both sides.
def reverse_between(head, left, right):
    dummy = ListNode(None, head)
    before = dummy
    for _ in range(left - 1):
        before = before.next
    current = before.next
    for _ in range(right - left):
        moving = current.next
        current.next = moving.next
        moving.next = before.next
        before.next = moving
    return dummy.next


assert list_to_array(reverse_between(array_to_list([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5] and list_to_array(reverse_between(array_to_list([1, 2, 3]), 1, 3)) == [3, 2, 1]
assert list_to_array(reverse_between(array_to_list([1, 2, 3]), 2, 2)) == [1, 2, 3] and list_to_array(reverse_between(array_to_list([1, 2, 3]), 2, 3)) == [1, 3, 2] and list_to_array(reverse_between(array_to_list([5]), 1, 1)) == [5]


# ---- 42 Reverse nodes in groups of k ------------------------------------------------------------------
# Approach: with a dummy head, `group_before` stands before each group. Find the k-th node of the group (if fewer than k nodes remain, stop: that last short group stays as it
# is). Reverse the group by turning its arrows round, starting with `previous` = the node after the group so the reversed part connects forward; then link group_before to the
# group's new first node (the old k-th) and continue after the old first node, which is now the group's last. k = 1 changes nothing. Only arrows change, never a value.
def reverse_in_groups(head, k):
    dummy = ListNode(None, head)
    group_before = dummy
    while True:
        kth = group_before
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next
        group_after = kth.next
        group_first = group_before.next
        previous = group_after
        current = group_first
        while current is not group_after:
            following = current.next
            current.next = previous
            previous = current
            current = following
        group_before.next = kth
        group_before = group_first


assert list_to_array(reverse_in_groups(array_to_list([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5] and list_to_array(reverse_in_groups(array_to_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
assert list_to_array(reverse_in_groups(array_to_list([1, 2, 3]), 1)) == [1, 2, 3] and reverse_in_groups(None, 3) is None and list_to_array(reverse_in_groups(array_to_list([1, 2, 3, 4]), 4)) == [4, 3, 2, 1]
assert list_to_array(reverse_in_groups(array_to_list([1, 2, 3]), 5)) == [1, 2, 3] and list_to_array(reverse_in_groups(array_to_list([1, 2, 3, 4, 5, 6]), 3)) == [3, 2, 1, 6, 5, 4]


# ---- 43 Find the intersection of two lists -----------------------------------------------------------------
# Approach: two lists may SHARE their last part (the very same node objects); equal values do not count. A set of the nodes of one list (`id` / identity is what a
# Python set uses for these nodes) answers it with extra memory. Without extra memory: count both lengths, advance the pointer of the LONGER list by the difference, then
# walk both together: the first node they have in common is the answer, because from there on both lists have the same number of nodes left.
def find_intersection_with_set(head_a, head_b):
    seen = set()
    current = head_a
    while current is not None:
        seen.add(current)
        current = current.next
    current = head_b
    while current is not None:
        if current in seen:
            return current
        current = current.next
    return None


def find_intersection(head_a, head_b):
    length_a = count_nodes(head_a)
    length_b = count_nodes(head_b)
    a = head_a
    b = head_b
    for _ in range(length_a - length_b):
        a = a.next
    for _ in range(length_b - length_a):
        b = b.next
    while a is not None and b is not None:
        if a is b:
            return a
        a = a.next
        b = b.next
    return None


shared_tail = array_to_list([8, 9])
list_a = array_to_list([1, 2])
nodes_of(list_a)[-1].next = shared_tail
list_b = array_to_list([5])
list_b.next = shared_tail
assert find_intersection(list_a, list_b) is shared_tail and find_intersection_with_set(list_a, list_b) is shared_tail and list_to_array(list_a) == [1, 2, 8, 9]
equal_a = array_to_list([1, 2])
equal_b = array_to_list([1, 2])
assert find_intersection(equal_a, equal_b) is None and find_intersection_with_set(equal_a, equal_b) is None and find_intersection(None, equal_a) is None and find_intersection(equal_a, None) is None
assert find_intersection(shared_tail, shared_tail) is shared_tail and find_intersection(list_a, list_a) is list_a and find_intersection(list_b, list_a) is shared_tail


# ---- 44 Insertion sort on a list ---------------------------------------------------------------------
# Approach: take the nodes one at a time (remember the next one BEFORE relinking) and insert each into its place in a growing sorted list that starts empty behind a
# dummy head. Walk `previous` forward while the next sorted node is <= the value, so equal values go AFTER existing ones and keep their original order (stable). No new nodes.
def insertion_sort_list(head):
    dummy = ListNode(None)
    current = head
    while current is not None:
        following = current.next
        previous = dummy
        while previous.next is not None and previous.next.value <= current.value:
            previous = previous.next
        current.next = previous.next
        previous.next = current
        current = following
    return dummy.next


assert list_to_array(insertion_sort_list(array_to_list([4, 2, 1, 3]))) == [1, 2, 3, 4] and insertion_sort_list(None) is None and list_to_array(insertion_sort_list(array_to_list([1]))) == [1]
tagged = array_to_list([2, 1, 2, 1])
tagged_nodes = nodes_of(tagged)
sorted_tagged = nodes_of(insertion_sort_list(tagged))
assert [node.value for node in sorted_tagged] == [1, 1, 2, 2] and sorted_tagged == [tagged_nodes[1], tagged_nodes[3], tagged_nodes[0], tagged_nodes[2]]  # stable
assert list_to_array(insertion_sort_list(array_to_list([3, 2, 1, 0, -1]))) == [-1, 0, 1, 2, 3]


# ---- 45 Merge many sorted lists ----------------------------------------------------------------------
# Approach: use the two-list merge (Problem 31) as a helper. Merging them one after another into a growing result re-walks the long result every time (quadratic in the worst
# case); merging them in PAIRS, round after round, halves the number of lists each round, so every node is touched only about log2(number of lists) times.
def merge_many_sorted_lists(heads):
    lists = [head for head in heads if head is not None]
    if len(lists) == 0:
        return None
    while len(lists) > 1:
        merged_round = []
        for index in range(0, len(lists) - 1, 2):
            merged_round.append(merge_sorted_lists(lists[index], lists[index + 1]))
        if len(lists) % 2 == 1:
            merged_round.append(lists[-1])
        lists = merged_round
    return lists[0]


assert list_to_array(merge_many_sorted_lists([array_to_list([1, 4]), array_to_list([2, 3]), array_to_list([0, 5])])) == [0, 1, 2, 3, 4, 5] and merge_many_sorted_lists([]) is None
assert merge_many_sorted_lists([None, None]) is None and list_to_array(merge_many_sorted_lists([None, array_to_list([1, 2])])) == [1, 2] and list_to_array(merge_many_sorted_lists([array_to_list([2]), array_to_list([1]), array_to_list([3]), array_to_list([0]), array_to_list([4])])) == [0, 1, 2, 3, 4]


# ---- 46 Deep copy with random pointers ---------------------------------------------------------------------
# Approach: a RandomNode has value, next and a random arrow that can point at ANY node of the list. Copying random straight across would point into the OLD list.
# First pass: make one new node per old node and remember it in a dict from old node to copy. Second pass: set copy.next and copy.random by LOOKING UP the copies of
# the old arrows' targets (None stays None).
class RandomNode:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.random = None


def clone_with_random(head):
    if head is None:
        return None
    copies = {}
    current = head
    while current is not None:
        copies[current] = RandomNode(current.value)
        current = current.next
    current = head
    while current is not None:
        copy = copies[current]
        copy.next = copies[current.next] if current.next is not None else None
        copy.random = copies[current.random] if current.random is not None else None
        current = current.next
    return copies[head]


rand_three = RandomNode(3)
rand_seven = RandomNode(7)
rand_nine = RandomNode(9)
rand_three.next = rand_seven
rand_seven.next = rand_nine
rand_three.random = rand_nine
rand_nine.random = rand_three
cloned = clone_with_random(rand_three)
cloned_nodes = [cloned, cloned.next, cloned.next.next]
original_nodes = [rand_three, rand_seven, rand_nine]
assert [node.value for node in cloned_nodes] == [3, 7, 9] and cloned_nodes[0].random is cloned_nodes[2] and cloned_nodes[1].random is None and cloned_nodes[2].random is cloned_nodes[0]
assert not {id(node) for node in cloned_nodes} & {id(node) for node in original_nodes} and cloned_nodes[2].next is None and rand_three.random is rand_nine and clone_with_random(None) is None


# ---- 47 Reverse a doubly linked list -----------------------------------------------------------------------
# Approach: every node already stores both neighbours, so reversing means swapping each node's prev and next. Read the original next BEFORE overwriting it (or you lose
# your place), swap, and remember the last node visited: after the walk that is the old tail, the new head.
def reverse_doubly_list(head):
    new_head = None
    current = head
    while current is not None:
        following = current.next
        current.next = current.prev
        current.prev = following
        new_head = current
        current = following
    return new_head


rev_list = build_doubly_list([1, 2, 3])
old_first = rev_list["head"]
reversed_doubly = reverse_doubly_list(rev_list["head"])
assert reversed_doubly.value == 3 and doubly_forwards(reversed_doubly) == [3, 2, 1] and doubly_backwards(old_first) == [1, 2, 3] and reversed_doubly.prev is None and old_first.next is None
assert reverse_doubly_list(None) is None and reverse_doubly_list(build_doubly_list([4])["head"]).value == 4


# ---- 48 Walk from the nearer end ---------------------------------------------------------------------------
# Approach: with a head AND a tail, reading index i does not have to start at the head. From the head it takes i hops, from the tail size - 1 - i hops. Walk from the
# head when that takes no more steps, otherwise from the tail, count the arrows followed (hops) and return {"value", "hops"}. An invalid index raises.
class NearestEndList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        node = DoublyNode(value)
        if self.tail is None:
            self.head = node
        else:
            node.prev = self.tail
            self.tail.next = node
        self.tail = node
        self.size += 1

    def get(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.size:
            raise IndexError("index " + str(index) + " is outside 0.." + str(self.size - 1))
        index = int(index)
        hops = 0
        if index <= self.size - 1 - index:
            current = self.head
            for _ in range(index):
                current = current.next
                hops += 1
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.prev
                hops += 1
        return {"value": current.value, "hops": hops}


nearest = NearestEndList()
for number in range(10):
    nearest.append(number)
assert nearest.get(2) == {"value": 2, "hops": 2} and nearest.get(8) == {"value": 8, "hops": 1} and nearest.get(0) == {"value": 0, "hops": 0} and nearest.get(9) == {"value": 9, "hops": 0}
assert nearest.get(4) == {"value": 4, "hops": 4} and nearest.get(5) == {"value": 5, "hops": 4}
for bad_index in (10, -1, 2.5):
    try:
        nearest.get(bad_index)
        raise AssertionError("expected an IndexError")
    except IndexError:
        pass


# ---- 49 A playlist with a cursor ------------------------------------------------------------------------
# Approach: a doubly linked list of Track nodes with head, tail and a `current` cursor. add inserts a new track RIGHT AFTER the current one (or as the first track
# when the playlist is empty) and moves the cursor onto it: fix the neighbours' arrows and the tail when the new track is last. next/previous move one step if possible
# and return the current title either way. remove_current unlinks the current track and moves the cursor to the next track, or if there is none to the previous one.
class Track:
    def __init__(self, title):
        self.title = title
        self.prev = None
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add(self, title):
        track = Track(title)
        if self.current is None:
            self.head = track
            self.tail = track
        else:
            track.prev = self.current
            track.next = self.current.next
            if self.current.next is None:
                self.tail = track
            else:
                self.current.next.prev = track
            self.current.next = track
        self.current = track

    def next(self):
        if self.current is not None and self.current.next is not None:
            self.current = self.current.next
        return self.current_title()

    def previous(self):
        if self.current is not None and self.current.prev is not None:
            self.current = self.current.prev
        return self.current_title()

    def remove_current(self):
        if self.current is None:
            return None
        removed = self.current
        before = removed.prev
        after = removed.next
        if before is None:
            self.head = after
        else:
            before.next = after
        if after is None:
            self.tail = before
        else:
            after.prev = before
        self.current = after if after is not None else before
        removed.prev = None
        removed.next = None
        return removed.title

    def current_title(self):
        return self.current.title if self.current is not None else None

    def titles(self):
        titles = []
        track = self.head
        while track is not None:
            titles.append(track.title)
            track = track.next
        return titles


playlist = Playlist()
playlist.add("A")
playlist.add("B")
assert playlist.previous() == "A"
playlist.add("C")
assert playlist.titles() == ["A", "C", "B"] and playlist.current_title() == "C"
assert playlist.next() == "B" and playlist.next() == "B" and playlist.remove_current() == "B" and playlist.current_title() == "C" and playlist.titles() == ["A", "C"] and playlist.tail.title == "C"
assert playlist.remove_current() == "C" and playlist.current_title() == "A" and playlist.remove_current() == "A" and playlist.current_title() is None and playlist.remove_current() is None
assert playlist.titles() == [] and playlist.head is None and playlist.tail is None and Playlist().next() is None and Playlist().previous() is None


# ---- 50 Design a linked list class ------------------------------------------------------------------------
# Approach: a singly linked list that keeps a DUMMY head and a size (and no tail). With the dummy in place, inserting and deleting at index 0 follow the same code as any
# other index: walk `previous` to the node BEFORE the target position (index steps from the dummy), then link or bypass. get returns -1 for an invalid index (values are non-negative,
# so -1 is safe); add_at_index (valid 0 .. size) and delete_at_index return True when they changed something and False otherwise.
class MyLinkedList:
    def __init__(self):
        self.dummy = ListNode(None)
        self.size = 0

    def node_before(self, index):
        previous = self.dummy
        for _ in range(index):
            previous = previous.next
        return previous

    def get(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.size:
            return -1
        return self.node_before(int(index)).next.value

    def add_at_head(self, value):
        self.add_at_index(0, value)

    def add_at_tail(self, value):
        self.add_at_index(self.size, value)

    def add_at_index(self, index, value):
        if not is_whole_number(index) or index < 0 or index > self.size:
            return False
        previous = self.node_before(int(index))
        previous.next = ListNode(value, previous.next)
        self.size += 1
        return True

    def delete_at_index(self, index):
        if not is_whole_number(index) or index < 0 or index >= self.size:
            return False
        previous = self.node_before(int(index))
        previous.next = previous.next.next
        self.size -= 1
        return True

    def to_array(self):
        return list_to_array(self.dummy.next)


my_list = MyLinkedList()
my_list.add_at_head(1)
my_list.add_at_tail(3)
assert my_list.add_at_index(1, 2) is True and my_list.get(1) == 2 and my_list.to_array() == [1, 2, 3] and my_list.size == 3
assert my_list.delete_at_index(1) is True and my_list.get(1) == 3 and my_list.add_at_index(9, 5) is False and my_list.to_array() == [1, 3]
assert my_list.get(2) == -1 and my_list.get(-1) == -1 and my_list.delete_at_index(2) is False and my_list.delete_at_index(-1) is False and my_list.add_at_index(2, 7) is True and my_list.to_array() == [1, 3, 7]
assert my_list.delete_at_index(0) is True and my_list.add_at_index(0, 0) is True and my_list.to_array() == [0, 3, 7] and MyLinkedList().get(0) == -1 and MyLinkedList().delete_at_index(0) is False

print("OK")
