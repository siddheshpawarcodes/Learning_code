"""
PYTHON SOLUTIONS: Binary Search Trees (all 50 practice problems)

JavaScript course, Phase 5, topic 8. The problems are in 05-data-structures/08-binary-search-trees/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (containsRecursive -> contains_recursive). null -> None,
objects like { before, after } -> dicts, arrays -> lists.

Python allows about 1000 nested calls by default, and several problems promise a height of up to 1000, so this
file raises the limit a little (next line). Problems that promise very tall chains (50,000 nodes) are solved with
loops instead, as the problems ask.
"""
import sys
from collections import deque

sys.setrecursionlimit(max(sys.getrecursionlimit(), 3000))


# ---- The BST kit (the Python version of the kit in "How to use this file") ------------------------------
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_tree(level_order):
    """Test helper: build a tree from a level-order list (None = missing child)."""
    if len(level_order) == 0 or level_order[0] is None:
        return None
    root = TreeNode(level_order[0])
    queue = deque([root])
    index = 1
    while queue and index < len(level_order):
        parent = queue.popleft()
        if index < len(level_order) and level_order[index] is not None:
            parent.left = TreeNode(level_order[index])
            queue.append(parent.left)
        index += 1
        if index < len(level_order) and level_order[index] is not None:
            parent.right = TreeNode(level_order[index])
            queue.append(parent.right)
        index += 1
    return root


def inorder_values(node):
    """Test helper: the values in inorder (sorted, when the tree is a BST). Written with a stack, so tall trees are safe."""
    visited, stack = [], []
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        visited.append(node.value)
        node = node.right
    return visited


def shape_of(node):
    """Test helper: 8(3(1,6),10) means 8 with left child 3(1,6) and right child 10; "." means no child."""
    if node is None:
        return "."
    if node.left is None and node.right is None:
        return str(node.value)
    return str(node.value) + "(" + shape_of(node.left) + "," + shape_of(node.right) + ")"


BIG = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]  # 8(3(1,6(4,7)),10(.,14(13,.))): the tree most examples use
BIG_SHAPE = "8(3(1,6(4,7)),10(.,14(13,.)))"


def big():
    return build_tree(BIG)


def chain_of(count):  # test helper: 1 -> 2 -> ... -> count, every node the RIGHT child of the one before
    root = node = TreeNode(1)
    for value in range(2, count + 1):
        node.right = TreeNode(value)
        node = node.right
    return root


assert shape_of(big()) == BIG_SHAPE and inorder_values(big()) == [1, 3, 4, 6, 7, 8, 10, 13, 14]


# ---- 01 Build a three-node BST -------------------------------------------------------------------------
# Approach: the middle value is the root, the smaller one its left child, the larger one its right child.
def build_three_node_bst(low, middle, high):
    root = TreeNode(middle)
    root.left = TreeNode(low)
    root.right = TreeNode(high)
    return root


assert shape_of(build_three_node_bst(1, 2, 3)) == "2(1,3)" and shape_of(build_three_node_bst(-5, 0, 40)) == "0(-5,40)"


# ---- 02 Go left, go right, or stop ------------------------------------------------------------------
# Approach: the one decision of every BST search, as a function of two numbers.
def next_step(node_value, target):
    if target == node_value:
        return "found"
    return "left" if target < node_value else "right"


assert next_step(8, 8) == "found" and next_step(8, 3) == "left" and next_step(8, 10) == "right"


# ---- 03 Search with recursion ---------------------------------------------------------------------------
# Approach: ask the correct subtree the same question; falling off the tree (None) means "not stored".
def contains_recursive(root, target):
    if root is None:
        return False
    if target == root.value:
        return True
    return contains_recursive(root.left if target < root.value else root.right, target)


assert contains_recursive(build_tree([8, 3, 10, 1, 6]), 6) is True and contains_recursive(build_tree([8, 3, 10, 1, 6]), 7) is False
assert contains_recursive(None, 7) is False and contains_recursive(chain_of(1000), 1000) is True


# ---- 04 Search with a loop ---------------------------------------------------------------------------------
# Approach: the same walk with a loop, returning the very NODE. A loop needs no call stack, so a chain of
# 100,000 nodes is fine.
def find_node_with_loop(root, target):
    current = root
    while current is not None:
        if target == current.value:
            return current
        current = current.left if target < current.value else current.right
    return None


small = build_tree([8, 3, 10, 1, 6])
assert find_node_with_loop(small, 3) is small.left and find_node_with_loop(small, 9) is None
assert find_node_with_loop(chain_of(100000), 100000).value == 100000


# ---- 05 Smallest and largest values -------------------------------------------------------------------------
# Approach: the smallest is at the end of the leftmost path, the largest at the end of the rightmost path.
def smallest_and_largest(root):
    if root is None:
        return None
    smallest = root
    while smallest.left is not None:
        smallest = smallest.left
    largest = root
    while largest.right is not None:
        largest = largest.right
    return {"smallest": smallest.value, "largest": largest.value}


assert smallest_and_largest(build_tree([8, 3, 10, 1, 6, None, 14])) == {"smallest": 1, "largest": 14}
assert smallest_and_largest(build_tree([5])) == {"smallest": 5, "largest": 5} and smallest_and_largest(None) is None


# ---- 06 Where would it land? -----------------------------------------------------------------------------
# Approach: walk as insert would. The parent is the last real node before an empty slot. Empty tree, or the value
# already stored: nothing would be inserted, so the answer is None.
def parent_of_new_value(root, value):
    current = root
    while current is not None:
        if value == current.value:
            return None
        child = current.left if value < current.value else current.right
        if child is None:
            return current.value
        current = child
    return None


assert parent_of_new_value(small, 5) == 6 and parent_of_new_value(small, 12) == 10
assert parent_of_new_value(small, 6) is None and parent_of_new_value(None, 5) is None


# ---- 07 Insert with recursion ------------------------------------------------------------------------------
# Approach: an empty spot becomes the new leaf; otherwise recurse into the correct side and reattach the result.
# A duplicate falls through unchanged.
def insert_recursive(root, value):
    if root is None:
        return TreeNode(value)
    if value < root.value:
        root.left = insert_recursive(root.left, value)
    elif value > root.value:
        root.right = insert_recursive(root.right, value)
    return root


tree = build_tree([8, 3, 10])
assert shape_of(insert_recursive(tree, 6)) == "8(3(.,6),10)" and shape_of(insert_recursive(None, 5)) == "5"
assert shape_of(insert_recursive(build_tree([8, 3, 10]), 3)) == "8(3,10)"


# ---- 08 Insert with a loop ---------------------------------------------------------------------------------
# Approach: walk down as in a search, stop on the node whose empty child slot is where the value belongs, and
# attach a new leaf there. Works on a 50,000-node chain.
def insert_with_loop(root, value):
    if root is None:
        return TreeNode(value)
    current = root
    while True:
        if value == current.value:
            return root  # a duplicate is ignored
        if value < current.value:
            if current.left is None:
                current.left = TreeNode(value)
                return root
            current = current.left
        else:
            if current.right is None:
                current.right = TreeNode(value)
                return root
            current = current.right


assert shape_of(insert_with_loop(build_tree([8, 3, 10]), 12)) == "8(3,10(.,12))" and shape_of(insert_with_loop(None, 4)) == "4"
long_chain = chain_of(50000)
insert_with_loop(long_chain, 50001)
assert find_node_with_loop(long_chain, 50001) is not None and shape_of(insert_with_loop(build_tree([8, 3, 10]), 8)) == "8(3,10)"


# ---- 09 Sort with a tree --------------------------------------------------------------------------------
# Approach: insert every number into an empty BST, then read the tree inorder. Repeats are stored once.
def tree_sort(numbers):
    root = None
    for number in numbers:
        root = insert_with_loop(root, number)
    return inorder_values(root)


numbers = [5, 2, 8, 2, 9, 1]
assert tree_sort(numbers) == [1, 2, 5, 8, 9] and numbers == [5, 2, 8, 2, 9, 1] and tree_sort([]) == []


# ---- 10 Print the search path -------------------------------------------------------------------------------
# Approach: the values of the nodes a search visits. A found target is last; a missing one ends the path at the
# last real node before the search fell off.
def search_path(root, target):
    path = []
    current = root
    while current is not None:
        path.append(current.value)
        if target == current.value:
            break
        current = current.left if target < current.value else current.right
    return path


assert search_path(big(), 7) == [8, 3, 6, 7] and search_path(big(), 5) == [8, 3, 6, 4] and search_path(None, 5) == []


# ---- 11 Floor of a target ----------------------------------------------------------------------------------
# Approach: going right means "this node is a candidate" (it is <= target, so it can only be beaten by something
# larger on the right); going left means this node is too big. Remember the last candidate.
def floor_value(root, target):
    best = None
    current = root
    while current is not None:
        if current.value == target:
            return current.value
        if current.value < target:
            best = current.value
            current = current.right
        else:
            current = current.left
    return best


assert floor_value(big(), 5) == 4 and floor_value(big(), 8) == 8 and floor_value(big(), 0) is None
assert floor_value(big(), 100) == 14 and floor_value(None, 5) is None


# ---- 12 Insert reports duplicates ------------------------------------------------------------------------
# Approach: the loop insert, but it answers whether a new leaf was attached. size goes up only then.
class TrackedBst:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
            self.size = 1
            return True
        current = self.root
        while True:
            if value == current.value:
                return False
            side = "left" if value < current.value else "right"
            child = getattr(current, side)
            if child is None:
                setattr(current, side, TreeNode(value))
                self.size += 1
                return True
            current = child

    def contains(self, value):
        return find_node_with_loop(self.root, value) is not None


tracked = TrackedBst()
assert tracked.insert(5) is True and tracked.insert(2) is True and tracked.insert(5) is False
assert tracked.size == 2 and tracked.contains(2) is True and tracked.contains(9) is False


# ---- 13 Fix the backwards search ------------------------------------------------------------------------------
# Approach: the bug was one of the two moves going to the WRONG side (smaller targets must go left, larger go
# right). Fixed:
def contains_backwards(root, target):
    current = root
    while current is not None:
        if target == current.value:
            return True
        if target < current.value:
            current = current.left  # smaller: go left
        else:
            current = current.right  # larger: go right
    return False


assert contains_backwards(build_tree([8, 3, 10]), 3) is True and contains_backwards(build_tree([8, 3, 10]), 9) is False
assert contains_backwards(build_tree([8, 3, 10]), 10) is True and contains_backwards(None, 1) is False


# ---- 14 Fix the overwriting insert ------------------------------------------------------------------------
# Approach: the bug assigned a NEW node to root.left / root.right even when something was already there, throwing
# the old subtree away. Only an EMPTY slot may receive the new leaf; otherwise keep walking down.
def insert_keeping_subtrees(root, value):
    if root is None:
        return TreeNode(value)
    current = root
    while True:
        if value == current.value:
            return root
        side = "left" if value < current.value else "right"
        if getattr(current, side) is None:
            setattr(current, side, TreeNode(value))
            return root
        current = getattr(current, side)


assert shape_of(insert_keeping_subtrees(build_tree([8, 3, 10, 1, 6]), 5)) == "8(3(1,6(5,.)),10)"
assert shape_of(insert_keeping_subtrees(None, 4)) == "4"


# ---- 15 Search a word tree ---------------------------------------------------------------------------
# Approach: the same search; strings compare alphabetically with < and > (a prefix comes first: "pea" < "peach").
def contains_word(root, word):
    return find_node_with_loop(root, word) is not None


words = build_tree(["mango", "apple", "peach", None, "banana"])
assert contains_word(words, "banana") is True and contains_word(words, "cherry") is False and contains_word(words, "pea") is False
assert contains_word(words, "peach") is True


# ---- 16 Height for an insertion order ---------------------------------------------------------------------
# Approach: insert in the given order, then count the levels with a queue. The same values build a short tree or a
# stick depending on the order.
def height_of(root):  # helper: height in edges, with a loop (-1 for the empty tree)
    if root is None:
        return -1
    height = -1
    level = [root]
    while level:
        height += 1
        level = [child for node in level for child in (node.left, node.right) if child is not None]
    return height


def height_for_order(values):
    root = None
    for value in values:
        root = insert_with_loop(root, value)
    return height_of(root)


assert height_for_order([4, 2, 6, 1, 3, 5, 7]) == 2 and height_for_order([1, 2, 3, 4, 5, 6, 7]) == 6
assert height_for_order([]) == -1 and height_for_order([3, 3, 3]) == 0 and height_for_order(list(range(2000))) == 1999


# ---- 17 Within the span of the tree --------------------------------------------------------------------
# Approach: the span runs from the smallest to the largest value: one walk down each edge, no search.
def is_within_span(root, value):
    span = smallest_and_largest(root)
    return span is not None and span["smallest"] <= value <= span["largest"]


assert is_within_span(build_tree([8, 3, 10, 1, 6, None, 14]), 5) is True and is_within_span(build_tree([8, 3, 10, 1, 6, None, 14]), 20) is False
assert is_within_span(None, 5) is False and is_within_span(build_tree([8, 3, 10, 1, 6, None, 14]), 14) is True


# ---- 18 Remove the smallest --------------------------------------------------------------------------
# Approach: the smallest node has no left child. Its right child (with the whole subtree) takes its place: it
# becomes the left child of the smallest node's parent, or the new root when the root itself is smallest.
def remove_smallest(root):
    if root is None:
        return None
    if root.left is None:
        return root.right
    parent = root
    node = root.left
    while node.left is not None:
        parent = node
        node = node.left
    parent.left = node.right
    return root


assert shape_of(remove_smallest(build_tree([8, 3, 10, 1, 6]))) == "8(3(.,6),10)"
assert shape_of(remove_smallest(build_tree([8, 3, 10, None, 6]))) == "8(6,10)" and shape_of(remove_smallest(build_tree([8, None, 10]))) == "10"
assert remove_smallest(None) is None and remove_smallest(build_tree([5])) is None


# ---- 19 Delete a leaf or one-child node -------------------------------------------------------------------
# Approach: find the node and remember its parent. With 0 or 1 children, the parent points at the node's only
# child (or None) instead. Two children, or not found: leave the tree alone.
def delete_simple_node(root, target):
    parent = None
    node = root
    while node is not None and node.value != target:
        parent = node
        node = node.left if target < node.value else node.right
    if node is None or (node.left is not None and node.right is not None):
        return root
    replacement = node.left if node.left is not None else node.right
    if parent is None:
        return replacement
    if parent.left is node:
        parent.left = replacement
    else:
        parent.right = replacement
    return root


start = "8(3(1,6),10(.,14))"
assert shape_of(delete_simple_node(build_tree([8, 3, 10, 1, 6, None, 14]), 1)) == "8(3(.,6),10(.,14))"
assert shape_of(delete_simple_node(build_tree([8, 3, 10, 1, 6, None, 14]), 10)) == "8(3(1,6),14)"
assert shape_of(delete_simple_node(build_tree([8, 3, 10, 1, 6, None, 14]), 3)) == start == shape_of(build_tree([8, 3, 10, 1, 6, None, 14]))
assert shape_of(delete_simple_node(build_tree([8, 3, 10, 1, 6, None, 14]), 99)) == start
assert shape_of(delete_simple_node(build_tree([8, None, 10]), 8)) == "10"


# ---- 20 Does the value fit its bounds ---------------------------------------------------------------------
# Approach: strictly between low and high; None means "no limit on that side". Equal to a limit is NOT allowed.
def fits_bounds(value, low, high):
    return (low is None or value > low) and (high is None or value < high)


assert fits_bounds(5, 3, 8) is True and fits_bounds(8, 3, 8) is False and fits_bounds(-100, None, 0) is True
assert fits_bounds(2, 3, None) is False and fits_bounds(3, 3, None) is False and fits_bounds(0, None, None) is True


# ---- 21 Successor of a value ---------------------------------------------------------------------------
# Approach: walk down from the root. Whenever the value is SMALLER than the node, that node is a candidate (a
# larger value) and the answer may be even closer on the left; otherwise go right. The last candidate wins.
def successor_of(root, value):
    candidate = None
    node = root
    while node is not None:
        if value < node.value:
            candidate = node.value
            node = node.left
        else:
            node = node.right
    return candidate


assert successor_of(big(), 3) == 4 and successor_of(big(), 7) == 8 and successor_of(big(), 14) is None
assert successor_of(big(), 1) == 3 and successor_of(big(), 13) == 14


# ---- 22 Predecessor and successor together ----------------------------------------------------------------
# Approach: one walk. A node smaller than the value is a candidate for `before` (go right for a closer one); a
# larger node is a candidate for `after` (go left). On an exact match, the neighbours are the extremes of the
# node's own subtrees: the rightmost of the left subtree and the leftmost of the right subtree.
def neighbours_of(root, value):
    before = after = None
    node = root
    while node is not None:
        if node.value < value:
            before = node.value
            node = node.right
        elif node.value > value:
            after = node.value
            node = node.left
        else:
            if node.left is not None:
                step = node.left
                while step.right is not None:
                    step = step.right
                before = step.value
            if node.right is not None:
                step = node.right
                while step.left is not None:
                    step = step.left
                after = step.value
            break
    return {"before": before, "after": after}


assert neighbours_of(big(), 5) == {"before": 4, "after": 6} and neighbours_of(big(), 8) == {"before": 7, "after": 10}
assert neighbours_of(big(), 0) == {"before": None, "after": 1} and neighbours_of(None, 3) == {"before": None, "after": None}
assert neighbours_of(big(), 20) == {"before": 14, "after": None}


# ---- 23 Kth smallest in a BST ---------------------------------------------------------------------------
# Approach: an inorder walk visits values from smallest to largest, so count the nodes as you visit them and stop
# at the k-th. A stack of nodes replaces recursion.
def kth_smallest(root, k):
    if k < 1:
        return None
    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.value
        node = node.right
    return None


assert kth_smallest(big(), 4) == 6 and kth_smallest(big(), 1) == 1 and kth_smallest(big(), 10) is None
assert kth_smallest(big(), 9) == 14 and kth_smallest(big(), 0) is None and kth_smallest(None, 1) is None


# ---- 24 Kth largest in a BST ---------------------------------------------------------------------------
# Approach: REVERSE inorder (right subtree, node, left subtree) visits values from largest to smallest. Same
# stack idea, with left and right swapped. Safe for a 50,000-node chain.
def kth_largest(root, k):
    if k < 1:
        return None
    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.right
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.value
        node = node.left
    return None


assert kth_largest(big(), 1) == 14 and kth_largest(big(), 3) == 10 and kth_largest(big(), 0) is None
assert kth_largest(big(), 9) == 1 and kth_largest(big(), 10) is None and kth_largest(chain_of(50000), 1) == 50000
assert kth_largest(chain_of(50000), 50000) == 1


# ---- 25 Range sum of a BST -------------------------------------------------------------------------------
# Approach: skip what cannot matter. A node below `low` is too small, and so is its whole left subtree: look only
# right. A node above `high` is too big, and so is its whole right subtree: look only left.
def range_sum(root, low, high):
    if root is None:
        return 0
    if root.value < low:
        return range_sum(root.right, low, high)
    if root.value > high:
        return range_sum(root.left, low, high)
    return root.value + range_sum(root.left, low, high) + range_sum(root.right, low, high)


assert range_sum(big(), 4, 10) == 35 and range_sum(big(), 11, 20) == 27 and range_sum(big(), 100, 200) == 0
assert range_sum(None, 1, 5) == 0 and range_sum(big(), 8, 8) == 8


# ---- 26 Validate a BST -----------------------------------------------------------------------------------
# Approach: checking each node against its OWN children is not enough (see 27). Carry a low and a high limit down:
# every node must lie strictly between them; going left tightens the high limit, going right the low limit.
def is_valid_bst(root, low=None, high=None):
    if root is None:
        return True
    if not fits_bounds(root.value, low, high):
        return False
    return is_valid_bst(root.left, low, root.value) and is_valid_bst(root.right, root.value, high)


assert is_valid_bst(build_tree([8, 3, 10, 1, 6])) is True and is_valid_bst(build_tree([5, 1, 6, None, None, 4, 7])) is False
assert is_valid_bst(build_tree([2, 2])) is False and is_valid_bst(None) is True and is_valid_bst(build_tree([2.5, 1.5, 3.5])) is True


# ---- 27 Fool the local check ---------------------------------------------------------------------------
# Approach: the local check only compares a node with its children. Put a value that is fine under its parent but
# wrong for a GRANDPARENT: 4 is smaller than its parent 6, yet it sits in the right subtree of 5.
def is_valid_local_only(node):
    if node is None:
        return True
    if node.left is not None and node.left.value >= node.value:
        return False
    if node.right is not None and node.right.value <= node.value:
        return False
    return is_valid_local_only(node.left) and is_valid_local_only(node.right)


def build_local_trap():
    return TreeNode(5, None, TreeNode(6, TreeNode(4)))  # 5 -> right 6 -> left 4


trap = build_local_trap()
assert is_valid_local_only(trap) is True and is_valid_bst(trap) is False and len(inorder_values(trap)) <= 4
assert is_valid_local_only(build_tree([5, 3, 8])) is True


# ---- 28 Lowest common ancestor in a BST ------------------------------------------------------------------
# Approach: no search needed. While both values are smaller than the node go left, while both are larger go
# right. The first node where they split (or that equals one of them) is the answer.
def lowest_common_ancestor(root, p, q):
    node = root
    while node is not None:
        if p < node.value and q < node.value:
            node = node.left
        elif p > node.value and q > node.value:
            node = node.right
        else:
            return node.value
    return None


assert lowest_common_ancestor(big(), 4, 7) == 6 and lowest_common_ancestor(big(), 1, 14) == 8
assert lowest_common_ancestor(big(), 3, 7) == 3 and lowest_common_ancestor(big(), 4, 4) == 4


# ---- 29 Is one value an ancestor of another --------------------------------------------------------------
# Approach: walk the path from the root to the descendant. The ancestor must be met strictly ABOVE it. A missing
# descendant (the walk falls off), a missing ancestor, or the same node all give False.
def is_ancestor_of(root, ancestor_value, descendant_value):
    seen_above = False
    node = root
    while node is not None:
        if node.value == descendant_value:
            return seen_above
        if node.value == ancestor_value:
            seen_above = True
        node = node.left if descendant_value < node.value else node.right
    return False


assert is_ancestor_of(big(), 3, 7) is True and is_ancestor_of(big(), 10, 7) is False and is_ancestor_of(big(), 7, 7) is False
assert is_ancestor_of(big(), 8, 13) is True and is_ancestor_of(big(), 3, 99) is False and is_ancestor_of(None, 1, 2) is False
assert is_ancestor_of(big(), 99, 7) is False and is_ancestor_of(big(), 7, 3) is False


# ---- 30 Sorted array to balanced BST ------------------------------------------------------------------
# Approach: the middle element is the root; build the left subtree from what is before it and the right subtree
# from what is after it. For an even count take the LEFT of the two middle ones: index (from + to) // 2.
def sorted_array_to_bst(sorted_values):
    def build(first, last):
        if first > last:
            return None
        middle = (first + last) // 2
        return TreeNode(sorted_values[middle], build(first, middle - 1), build(middle + 1, last))

    return build(0, len(sorted_values) - 1)


assert shape_of(sorted_array_to_bst([1, 2, 3, 4, 5, 6, 7])) == "4(2(1,3),6(5,7))"
assert shape_of(sorted_array_to_bst([1, 2, 3, 4])) == "2(1,3(.,4))" and sorted_array_to_bst([]) is None
assert height_of(sorted_array_to_bst(list(range(5000)))) <= 12


# ---- 31 Delete a value in all three cases ---------------------------------------------------------------
# Approach: a leaf is removed; a node with one child is replaced by that child. A node with TWO children copies up
# its predecessor (the largest value of its left subtree), and then that predecessor node (it has no right child)
# is removed from the left subtree. Not stored: nothing changes.
def delete_value(root, target):
    parent = None
    node = root
    while node is not None and node.value != target:
        parent = node
        node = node.left if target < node.value else node.right
    if node is None:
        return root
    if node.left is not None and node.right is not None:
        pred_parent = node
        pred = node.left
        while pred.right is not None:
            pred_parent = pred
            pred = pred.right
        node.value = pred.value  # copy up the predecessor's value ...
        if pred_parent is node:  # ... then unlink the predecessor node (its left child, if any, takes its place)
            pred_parent.left = pred.left
        else:
            pred_parent.right = pred.left
        return root
    replacement = node.left if node.left is not None else node.right
    if parent is None:
        return replacement
    if parent.left is node:
        parent.left = replacement
    else:
        parent.right = replacement
    return root


def fresh31():
    return build_tree([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])


assert shape_of(delete_value(fresh31(), 4)) == "8(3(1,6(.,7)),10(.,14(13,.)))"
assert shape_of(delete_value(fresh31(), 3)) == "8(1(.,6(4,7)),10(.,14(13,.)))"
assert shape_of(delete_value(fresh31(), 8)) == "7(3(1,6(4,.)),10(.,14(13,.)))"
assert shape_of(delete_value(fresh31(), 99)) == BIG_SHAPE and delete_value(None, 1) is None
assert shape_of(delete_value(fresh31(), 10)) == "8(3(1,6(4,7)),14(13,.))" and delete_value(build_tree([5]), 5) is None


# ---- 32 Closest stored value in a BST ------------------------------------------------------------------
# Approach: the closest value is the floor or the ceiling of the target, and both lie on the search path. So look
# at every node on the path, keep the nearest (the SMALLER one on a tie).
def closest_value(root, target):
    best = None
    node = root
    while node is not None:
        if best is None or abs(node.value - target) < abs(best - target) or (
            abs(node.value - target) == abs(best - target) and node.value < best
        ):
            best = node.value
        if target == node.value:
            return node.value
        node = node.left if target < node.value else node.right
    return best


assert closest_value(big(), 12) == 13 and closest_value(big(), 5) == 4 and closest_value(big(), 100) == 14
assert closest_value(big(), 0) == 1 and closest_value(None, 3) is None and closest_value(big(), 9) == 8


# ---- 33 First out-of-order value ---------------------------------------------------------------------
# Approach: a binary tree is a BST exactly when its inorder sequence is strictly increasing. Walk inorder with a
# stack and return the first value that is not larger than the one before it.
def first_out_of_order(root):
    stack = []
    node = root
    previous = None
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if previous is not None and node.value <= previous:
            return node.value
        previous = node.value
        node = node.right
    return None


assert first_out_of_order(build_tree([8, 3, 10, 1, 6])) is None and first_out_of_order(build_tree([5, 1, 6, None, None, 4, 7])) == 4
assert first_out_of_order(build_tree([2, 2])) == 2 and first_out_of_order(None) is None and first_out_of_order(chain_of(50000)) is None


# ---- 34 Smallest gap between values ---------------------------------------------------------------------
# Approach: the two closest values are NEIGHBOURS in sorted order, and an inorder walk visits values in sorted
# order, so compare each value with the one just before it.
def smallest_gap(root):
    values = inorder_values(root)
    if len(values) < 2:
        return None
    return min(values[i] - values[i - 1] for i in range(1, len(values)))


assert smallest_gap(big()) == 1 and smallest_gap(build_tree([10, 5, 20])) == 5 and smallest_gap(build_tree([7])) is None
assert smallest_gap(None) is None


# ---- 35 Two sum in a BST --------------------------------------------------------------------------------
# Approach: for every node the partner it needs is target - value; look for it with a BST search instead of
# scanning the whole tree. A node cannot pair with itself: a partner equal to the value is the same node.
def has_two_sum(root, target):
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        partner = target - node.value
        if partner != node.value and find_node_with_loop(root, partner) is not None:
            return True
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    return False


assert has_two_sum(build_tree([4, 2, 6]), 8) is True and has_two_sum(build_tree([4, 2, 6]), 4) is False
assert has_two_sum(None, 5) is False and has_two_sum(big(), 21) is True and has_two_sum(big(), 100) is False


# ---- 36 Rebuild a tree from its preorder -----------------------------------------------------------------
# Approach: insert the values into an empty BST in preorder order. Every node arrives after its parent, so each
# one lands in its original place.
def rebuild_from_preorder(preorder):
    root = None
    for value in preorder:
        root = insert_with_loop(root, value)
    return root


assert shape_of(rebuild_from_preorder([8, 3, 1, 6, 4, 7, 10, 14, 13])) == BIG_SHAPE
assert shape_of(rebuild_from_preorder([2, 1, 3])) == "2(1,3)" and rebuild_from_preorder([]) is None


# ---- 37 Convert to a greater tree --------------------------------------------------------------------------
# Approach: visit from the LARGEST to the smallest (right subtree, node, left subtree), keep a running total of the
# values already visited, and add it to each node. One pass, in place.
def convert_to_greater_tree(root):
    total = 0
    stack = []
    node = root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.right
        node = stack.pop()
        total += node.value
        node.value = total
        node = node.left
    return root


assert shape_of(convert_to_greater_tree(build_tree([5, 2, 13]))) == "18(20,13)" and shape_of(convert_to_greater_tree(build_tree([7]))) == "7"
assert convert_to_greater_tree(None) is None


# ---- 38 LCA when values may be missing ----------------------------------------------------------------
# Approach: first check that BOTH values are stored, then use the walk of problem 28.
def lca_if_both_present(root, p, q):
    if find_node_with_loop(root, p) is None or find_node_with_loop(root, q) is None:
        return None
    return lowest_common_ancestor(root, p, q)


assert lca_if_both_present(big(), 4, 7) == 6 and lca_if_both_present(big(), 4, 99) is None
assert lca_if_both_present(big(), 4, 4) == 4 and lca_if_both_present(None, 1, 1) is None and lca_if_both_present(big(), 99, 4) is None


# ---- 39 Is the tree height-balanced ---------------------------------------------------------------------
# Approach: for EVERY node the two subtree heights may differ by at most 1. Compute heights bottom-up and stop
# early: a helper returns the height, or -2 (a marker) as soon as some node is unbalanced, so no height is
# computed twice.
def is_height_balanced(root):
    def height(node):
        if node is None:
            return -1
        left = height(node.left)
        if left == -2:
            return -2
        right = height(node.right)
        if right == -2 or abs(left - right) > 1:
            return -2
        return 1 + max(left, right)

    return height(root) != -2


assert is_height_balanced(build_tree([3, 9, 20, None, None, 15, 7])) is True and is_height_balanced(build_tree([1, None, 2, None, 3])) is False
assert is_height_balanced(build_tree([1, 2, 5, 3, None, 6, 7, 4])) is False and is_height_balanced(None) is True


# ---- 40 The cost of sorted input ---------------------------------------------------------------------
# Approach: insert in order, counting one comparison for every node you pass. The first value costs 0. Sorted
# input builds a stick: 0 + 1 + 2 + ... = n(n-1)/2 comparisons; a shuffled order stays near n log n.
def count_insert_comparisons(values):
    root = None
    comparisons = 0
    for value in values:
        if root is None:
            root = TreeNode(value)
            continue
        node = root
        while True:
            comparisons += 1
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, TreeNode(value))
                break
            node = child
    return comparisons


assert count_insert_comparisons([1, 2, 3, 4, 5]) == 10 and count_insert_comparisons([3, 2, 4, 1, 5]) == 6
assert count_insert_comparisons([]) == 0 and count_insert_comparisons(list(range(1, 201))) == 200 * 199 // 2


# ---- 41 Kth smallest with stored sizes --------------------------------------------------------------------
# Approach: every node stores the size of its subtree. insert (after a duplicate check) adds one to the size of
# every node on the path. To find the k-th smallest, compare k with the size of the left subtree: it is this node,
# or it lies to the left, or it is the (k - left - 1)-th on the right. O(height), no visiting k nodes.
class SizedNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.size = 1  # nodes in the subtree rooted here, including this node


class SizedBst:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if find_node_with_loop(self.root, value) is not None:
            return False
        if self.root is None:
            self.root = SizedNode(value)
            return True
        node = self.root
        while True:
            node.size += 1
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, SizedNode(value))
                return True
            node = child

    def kth_smallest(self, k):
        if self.root is None or k < 1 or k > self.root.size:
            return None
        node = self.root
        while node is not None:
            left_size = node.left.size if node.left is not None else 0
            if k == left_size + 1:
                return node.value
            if k <= left_size:
                node = node.left
            else:
                k -= left_size + 1
                node = node.right
        return None

    def count_less_than(self, value):
        count = 0
        node = self.root
        while node is not None:
            if value <= node.value:
                node = node.left
            else:
                count += (node.left.size if node.left is not None else 0) + 1  # this node and its whole left subtree
                node = node.right
        return count


sized = SizedBst()
assert [sized.insert(v) for v in (5, 2, 8, 1, 3, 9)] == [True] * 6 and sized.insert(5) is False
assert sized.kth_smallest(1) == 1 and sized.kth_smallest(4) == 5 and sized.kth_smallest(7) is None and sized.kth_smallest(0) is None
assert sized.count_less_than(5) == 3 and sized.count_less_than(100) == 6 and sized.count_less_than(1) == 0 and sized.root.size == 6


# ---- 42 A BST iterator ---------------------------------------------------------------------------------
# Approach: keep only a stack of nodes whose own value and right subtree are still waiting: the left spine of the
# tree. next() pops the top (the smallest), then pushes the left spine of that node's right subtree. O(height)
# memory, and each next() is cheap on average.
class BstIterator:
    def __init__(self, root):
        self.stack = []
        self.push_left_spine(root)

    def push_left_spine(self, node):
        while node is not None:
            self.stack.append(node)
            node = node.left

    def has_next(self):
        return len(self.stack) > 0

    def next(self):
        if not self.stack:
            return None
        node = self.stack.pop()
        self.push_left_spine(node.right)
        return node.value


iterator = BstIterator(build_tree([8, 3, 10]))
assert iterator.next() == 3 and iterator.has_next() is True and iterator.next() == 8 and iterator.next() == 10
assert iterator.has_next() is False and iterator.next() is None
walked = []
iterator = BstIterator(big())
while iterator.has_next():
    walked.append(iterator.next())
assert walked == inorder_values(big()) and BstIterator(None).has_next() is False
assert BstIterator(chain_of(50000)).next() == 1


# ---- 43 Trim a BST to a range -------------------------------------------------------------------------
# Approach: a node BELOW low and its whole left subtree are discarded: the answer is the trimmed RIGHT subtree. A
# node ABOVE high and its whole right subtree are discarded: the answer is the trimmed LEFT subtree. Otherwise
# keep the node and trim both sides.
def trim_to_range(root, low, high):
    if root is None:
        return None
    if root.value < low:
        return trim_to_range(root.right, low, high)
    if root.value > high:
        return trim_to_range(root.left, low, high)
    root.left = trim_to_range(root.left, low, high)
    root.right = trim_to_range(root.right, low, high)
    return root


assert shape_of(trim_to_range(big(), 4, 10)) == "8(6(4,7),10)" and trim_to_range(big(), 100, 200) is None
assert shape_of(trim_to_range(big(), 8, 8)) == "8" and shape_of(trim_to_range(big(), 0, 100)) == BIG_SHAPE


# ---- 44 Recover two swapped values -------------------------------------------------------------------------
# Approach: an inorder walk of a valid BST increases. After two values are swapped there are one or two places
# where a value is SMALLER than the one before it. The first such place gives the first wrong node (the larger,
# earlier one); the LAST such place gives the second (the smaller, later one). Swap their values back.
def recover_swapped_values(root):
    stack = []
    node = root
    previous = first = second = None
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if previous is not None and node.value < previous.value:
            if first is None:
                first = previous
            second = node
        previous = node
        node = node.right
    if first is not None:
        first.value, second.value = second.value, first.value
    return root


assert shape_of(recover_swapped_values(build_tree([4, 6, 2, 1, 3, 5, 7]))) == "4(2(1,3),6(5,7))"
assert shape_of(recover_swapped_values(build_tree([3, 2, 5, 1, 4]))) == "4(2(1,3),5)"
assert shape_of(recover_swapped_values(build_tree([8, 3, 10]))) == "8(3,10)" and recover_swapped_values(None) is None


# ---- 45 Merge two BSTs into a balanced BST ------------------------------------------------------------
# Approach: (1) read each tree inorder into a sorted list (with a stack: the input may be a chain), (2) merge the
# two sorted lists with one index each, keeping a value that is in both only once (no sort()), (3) build a
# balanced BST from the merged list as in problem 30.
def merge_into_balanced_bst(root_a, root_b):
    first, second = inorder_values(root_a), inorder_values(root_b)
    merged = []
    i = j = 0
    while i < len(first) or j < len(second):
        if j == len(second) or (i < len(first) and first[i] < second[j]):
            value = first[i]
            i += 1
        elif i == len(first) or second[j] < first[i]:
            value = second[j]
            j += 1
        else:  # equal: store it once
            value = first[i]
            i += 1
            j += 1
        merged.append(value)
    return sorted_array_to_bst(merged)


assert shape_of(merge_into_balanced_bst(build_tree([2, 1, 3]), build_tree([6, 5, 7]))) == "3(1(.,2),6(5,7))"
assert shape_of(merge_into_balanced_bst(build_tree([5, 3, 8]), build_tree([8, 3, 10]))) == "5(3,8(.,10))"
assert merge_into_balanced_bst(None, None) is None and shape_of(merge_into_balanced_bst(None, build_tree([2]))) == "2"
assert height_of(merge_into_balanced_bst(chain_of(3000), None)) <= 12


# ---- 46 A multiset with counts -------------------------------------------------------------------------
# Approach: each node keeps a count. add: a new node with count 1, or count + 1. removeOne: lower the count; when the
# LAST copy goes, remove the node in the three delete cases, copying up BOTH the successor's value and its count.
class CountNode:
    def __init__(self, value):
        self.value = value
        self.count = 1
        self.left = None
        self.right = None


class CountingTree:
    def __init__(self):
        self.root = None
        self.total = 0

    def add(self, value):
        self.total += 1
        if self.root is None:
            self.root = CountNode(value)
            return
        node = self.root
        while True:
            if value == node.value:
                node.count += 1
                return
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, CountNode(value))
                return
            node = child

    def count_of(self, value):
        node = find_node_with_loop(self.root, value)
        return 0 if node is None else node.count

    def remove_one(self, value):
        parent = None
        node = self.root
        while node is not None and node.value != value:
            parent = node
            node = node.left if value < node.value else node.right
        if node is None:
            return False
        self.total -= 1
        if node.count > 1:
            node.count -= 1
            return True
        if node.left is not None and node.right is not None:
            succ_parent = node
            succ = node.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left
            node.value, node.count = succ.value, succ.count  # copy up the successor's value AND count
            if succ_parent is node:
                succ_parent.right = succ.right
            else:
                succ_parent.left = succ.right
            return True
        replacement = node.left if node.left is not None else node.right
        if parent is None:
            self.root = replacement
        elif parent.left is node:
            parent.left = replacement
        else:
            parent.right = replacement
        return True

    def to_sorted_array(self):
        result = []
        stack = []
        node = self.root
        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.extend([node.value] * node.count)
            node = node.right
        return result


bag = CountingTree()
for value in (5, 3, 5, 8, 5):
    bag.add(value)
assert bag.count_of(5) == 3 and bag.total == 5 and bag.to_sorted_array() == [3, 5, 5, 5, 8]
assert bag.remove_one(5) is True and bag.count_of(5) == 2 and bag.remove_one(3) is True and bag.count_of(3) == 0
assert bag.remove_one(99) is False and bag.to_sorted_array() == [5, 5, 8] and bag.total == 3
two_kids = CountingTree()
for value in (5, 3, 8, 7, 9, 7):
    two_kids.add(value)
assert two_kids.remove_one(5) is True and two_kids.to_sorted_array() == [3, 7, 7, 8, 9] and two_kids.count_of(7) == 2
assert two_kids.remove_one(7) is True and two_kids.remove_one(7) is True and two_kids.to_sorted_array() == [3, 8, 9]


# ---- 47 Verify a preorder sequence ---------------------------------------------------------------------
# Approach: read left to right. Each value pushes a LOWER limit: when a value is larger than the stack top we are
# leaving a left subtree, so pop it (that popped value becomes the new lower limit: everything from here on must
# be above it). A value below the current lower limit cannot be in this position.
def is_valid_preorder(values):
    low = float("-inf")
    stack = []
    for value in values:
        if value < low:
            return False
        while stack and stack[-1] < value:
            low = stack.pop()
        stack.append(value)
    return True


assert is_valid_preorder([8, 3, 1, 6, 4, 7, 10, 14, 13]) is True and is_valid_preorder([5, 2, 6, 1, 3]) is False
assert is_valid_preorder([]) is True and is_valid_preorder([2, 1, 3]) is True and is_valid_preorder([1, 2, 3]) is True


# ---- 48 Calendar of non-overlapping bookings ------------------------------------------------------------
# Approach: a BST ordered by start time. Bookings never overlap, so at each node the new interval [start, end)
# is entirely BEFORE it (end <= node.start: go left), entirely AFTER it (start >= node.end: go right), or it
# overlaps (reject). An empty slot is where the new booking is stored.
class BookingNode:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.left = None
        self.right = None


class BookingCalendar:
    def __init__(self):
        self.root = None

    def book(self, start, end):
        if self.root is None:
            self.root = BookingNode(start, end)
            return True
        node = self.root
        while True:
            if end <= node.start:
                if node.left is None:
                    node.left = BookingNode(start, end)
                    return True
                node = node.left
            elif start >= node.end:
                if node.right is None:
                    node.right = BookingNode(start, end)
                    return True
                node = node.right
            else:
                return False


calendar = BookingCalendar()
assert [calendar.book(10, 20), calendar.book(15, 25), calendar.book(20, 30), calendar.book(5, 10), calendar.book(0, 100)] == [True, False, True, True, False]
assert calendar.book(30, 31) is True and calendar.book(9, 11) is False


# ---- 49 Latest version at or before a time ------------------------------------------------------------------
# Approach: a BST ordered by time. set replaces the value of an existing time. getAtOrBefore is the FLOOR walk
# of problem 11: going right records a candidate that is not later than the time.
class TimeNode:
    def __init__(self, time, value):
        self.time = time
        self.value = value
        self.left = None
        self.right = None


class VersionTimeline:
    def __init__(self):
        self.root = None

    def set(self, time, value):
        if self.root is None:
            self.root = TimeNode(time, value)
            return
        node = self.root
        while True:
            if time == node.time:
                node.value = value
                return
            side = "left" if time < node.time else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, TimeNode(time, value))
                return
            node = child

    def get_at_or_before(self, time):
        best = None
        node = self.root
        while node is not None:
            if node.time == time:
                return node.value
            if node.time < time:
                best = node
                node = node.right
            else:
                node = node.left
        return None if best is None else best.value


timeline = VersionTimeline()
timeline.set(10, "a")
timeline.set(30, "c")
timeline.set(20, "b")
assert timeline.get_at_or_before(25) == "b" and timeline.get_at_or_before(30) == "c" and timeline.get_at_or_before(5) is None
timeline.set(20, "B")
assert timeline.get_at_or_before(25) == "B" and timeline.get_at_or_before(1000) == "c" and VersionTimeline().get_at_or_before(1) is None


# ---- 50 Design a sorted set -----------------------------------------------------------------------------
# Approach: a BST of distinct numbers. add and has are the loop insert and search; remove reuses delete_value
# (all three cases, problem 31) once we know the value is stored; floor is problem 11, ceiling its mirror image;
# toArray reads the tree inorder.
class SetNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class SortedSet:
    def __init__(self):
        self.root = None
        self.size = 0

    def add(self, value):
        if self.root is None:
            self.root = SetNode(value)
            self.size = 1
            return True
        node = self.root
        while True:
            if value == node.value:
                return False
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, SetNode(value))
                self.size += 1
                return True
            node = child

    def has(self, value):
        return find_node_with_loop(self.root, value) is not None

    def remove(self, value):
        if not self.has(value):
            return False
        self.root = delete_value(self.root, value)
        self.size -= 1
        return True

    def min(self):
        span = smallest_and_largest(self.root)
        return None if span is None else span["smallest"]

    def max(self):
        span = smallest_and_largest(self.root)
        return None if span is None else span["largest"]

    def floor(self, value):
        return floor_value(self.root, value)

    def ceiling(self, value):
        best = None
        node = self.root
        while node is not None:
            if node.value == value:
                return node.value
            if node.value > value:
                best = node.value
                node = node.left
            else:
                node = node.right
        return best

    def to_array(self):
        return inorder_values(self.root)


sorted_set = SortedSet()
assert [sorted_set.add(v) for v in (20, 10, 30, 25, 5)] == [True] * 5 and sorted_set.add(10) is False
assert sorted_set.to_array() == [5, 10, 20, 25, 30] and sorted_set.floor(24) == 20 and sorted_set.ceiling(24) == 25
assert sorted_set.floor(4) is None and sorted_set.ceiling(31) is None and sorted_set.remove(20) is True
assert sorted_set.to_array() == [5, 10, 25, 30] and sorted_set.min() == 5 and sorted_set.max() == 30 and sorted_set.size == 4
assert sorted_set.remove(20) is False and sorted_set.has(25) is True and sorted_set.has(20) is False
assert SortedSet().min() is None and SortedSet().max() is None and SortedSet().to_array() == [] and SortedSet().size == 0


print("OK")
