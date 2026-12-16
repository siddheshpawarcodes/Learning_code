"""
PYTHON SOLUTIONS: Trees and Binary Trees (all 50 practice problems)

JavaScript course, Phase 5, topic 7. The problems are in 05-data-structures/07-trees-and-binary-trees/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (leftEdgeValues -> left_edge_values). null -> None,
objects like { nodes, leaves, internal } -> dicts, arrays -> lists.

One Python difference to know: Python allows only about 1000 nested calls by default, JavaScript allows about
10000. The recursive solutions here are written the way the topic teaches recursion and are fine for ordinary
trees. For a very tall (chain-like) tree, use the loop versions, which problems 19, 26-29, 33 and 48 are about,
or raise the limit with sys.setrecursionlimit.
"""
from collections import deque


# ---- The tree kit (the Python version of the kit in "How to use this file") ------------------------------
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_tree(level_order):
    """Test helper: build a tree from a level-order list (None marks a missing child)."""
    if len(level_order) == 0 or level_order[0] is None:
        return None
    root = TreeNode(level_order[0])
    queue = [root]
    front = 0
    index = 1
    while front < len(queue) and index < len(level_order):
        parent = queue[front]
        front += 1
        if index < len(level_order) and level_order[index] is not None:
            parent.left = TreeNode(level_order[index])
            queue.append(parent.left)
        index += 1
        if index < len(level_order) and level_order[index] is not None:
            parent.right = TreeNode(level_order[index])
            queue.append(parent.right)
        index += 1
    return root


def tree_to_level_array(root):
    """Test helper: read a tree back into a level-order list (the reverse of build_tree)."""
    result = []
    if root is None:
        return result
    queue = [root]
    front = 0
    while front < len(queue):
        node = queue[front]
        front += 1
        if node is None:
            result.append(None)
        else:
            result.append(node.value)
            queue.append(node.left)
            queue.append(node.right)
    while result[-1] is None:
        result.pop()
    return result


SAMPLE = [1, 2, 3, 4, 5, None, 6, None, None, 7]  # the tree most examples use: 1 / 2 3 / 4 5 . 6 / . . 7


def sample():
    return build_tree(SAMPLE)


# ---- 01 Link a root and two children -------------------------------------------------------------------
# Approach: make three nodes and connect them with .left and .right. The root IS the whole tree.
def make_small_tree(root_value, left_value, right_value):
    root = TreeNode(root_value)
    root.left = TreeNode(left_value)
    root.right = TreeNode(right_value)
    return root


small = make_small_tree(1, 2, 3)
assert tree_to_level_array(small) == [1, 2, 3] and small.left.left is None and small.right.right is None
same = make_small_tree("a", "a", "a")
assert same.left is not same.right and same.left is not same and same.left.value == same.right.value == "a"


# ---- 02 Is it a leaf --------------------------------------------------------------------------------
# Approach: a leaf has no children. Compare with None (`is None`): a value 0 or "" is not "no child".
def is_leaf_node(node):
    return node.left is None and node.right is None


assert is_leaf_node(TreeNode(5)) is True and is_leaf_node(TreeNode(0)) is True
assert is_leaf_node(TreeNode(1, None, TreeNode(2))) is False


# ---- 03 Count the children ------------------------------------------------------------------------------
# Approach: look only at THIS node: one point for each side that is not None.
def count_children(node):
    return (node.left is not None) + (node.right is not None)


assert count_children(TreeNode(1)) == 0 and count_children(TreeNode(1, None, TreeNode(2))) == 1
assert count_children(TreeNode(1, TreeNode(2), TreeNode(3))) == 2 and count_children(TreeNode(1, TreeNode(2))) == 1


# ---- 04 Follow the left edge -------------------------------------------------------------------------------
# Approach: a loop, like walking a linked list, that only follows .left.
def left_edge_values(root):
    values = []
    node = root
    while node is not None:
        values.append(node.value)
        node = node.left
    return values


assert left_edge_values(build_tree([1, 2, 3, 4, 5])) == [1, 2, 4] and left_edge_values(build_tree([1, None, 3])) == [1]
assert left_edge_values(None) == []


# ---- 05 Count every node -----------------------------------------------------------------------------------
# Approach: the empty tree has 0 nodes; any other tree has the root plus its left subtree plus its right subtree.
def count_all_nodes(root):
    if root is None:
        return 0
    return 1 + count_all_nodes(root.left) + count_all_nodes(root.right)


assert count_all_nodes(sample()) == 7 and count_all_nodes(None) == 0


# ---- 06 Add up the values --------------------------------------------------------------------------------
# Approach: the same recursion; each node contributes its own value instead of 1.
def total_of_values(root):
    if root is None:
        return 0
    return root.value + total_of_values(root.left) + total_of_values(root.right)


assert total_of_values(build_tree([5, 2, -1, 4])) == 10 and total_of_values(None) == 0


# ---- 07 Count the leaves ----------------------------------------------------------------------------------
# Approach: two stopping rules: the empty tree has no leaves, and a leaf counts as exactly one.
def number_of_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return number_of_leaves(root.left) + number_of_leaves(root.right)


assert number_of_leaves(sample()) == 3 and number_of_leaves(build_tree([8])) == 1 and number_of_leaves(None) == 0


# ---- 08 Height of a tree ----------------------------------------------------------------------------------
# Approach: the taller subtree plus one edge down to it. The empty tree is -1, so a single node comes out as 0.
def height_in_edges(root):
    if root is None:
        return -1
    return 1 + max(height_in_edges(root.left), height_in_edges(root.right))


assert height_in_edges(sample()) == 3 and height_in_edges(build_tree([8])) == 0 and height_in_edges(None) == -1


# ---- 09 Preorder values ---------------------------------------------------------------------------------------
# Approach: node, then left subtree, then right subtree. One list collects the values as the walk goes.
def preorder_list(root):
    values = []

    def walk(node):
        if node is None:
            return
        values.append(node.value)
        walk(node.left)
        walk(node.right)

    walk(root)
    return values


assert preorder_list(sample()) == [1, 2, 4, 5, 7, 3, 6] and preorder_list(None) == []


# ---- 10 Postorder values --------------------------------------------------------------------------------------
# Approach: left subtree, right subtree, THEN the node: every node comes after all of its descendants.
def postorder_list(root):
    values = []

    def walk(node):
        if node is None:
            return
        walk(node.left)
        walk(node.right)
        values.append(node.value)

    walk(root)
    return values


assert postorder_list(sample()) == [4, 7, 5, 2, 6, 3, 1] and postorder_list(build_tree([4])) == [4]


# ---- 11 Inorder values -------------------------------------------------------------------------------------------
# Approach: left subtree, the node, right subtree. It reads the picture left to right (and is sorted only for a
# binary SEARCH tree, the next topic).
def inorder_list(root):
    values = []

    def walk(node):
        if node is None:
            return
        walk(node.left)
        values.append(node.value)
        walk(node.right)

    walk(root)
    return values


assert inorder_list(sample()) == [4, 2, 7, 5, 1, 3, 6] and inorder_list(build_tree([1, 2, 3])) == [2, 1, 3]


# ---- 12 Largest value in a tree ----------------------------------------------------------------------------------
# Approach: start from this node's value and let each non-empty subtree try to beat it. The empty tree answers
# None, which is never allowed to win (so all-negative trees work).
def largest_value(root):
    if root is None:
        return None
    best = root.value
    for child in (root.left, root.right):
        candidate = largest_value(child)
        if candidate is not None and candidate > best:
            best = candidate
    return best


assert largest_value(build_tree([3, 9, -2])) == 9 and largest_value(build_tree([-5, -2, -9])) == -2
assert largest_value(None) is None


# ---- 13 Is this value in the tree ---------------------------------------------------------------------------------
# Approach: it is here, or in the left subtree, or in the right subtree. `or` stops at the first True (early exit).
def contains_value(root, target):
    if root is None:
        return False
    return root.value == target or contains_value(root.left, target) or contains_value(root.right, target)


assert contains_value(build_tree([1, 2, 3, 4, 5]), 5) is True and contains_value(build_tree([1, 2, 3, 4, 5]), 9) is False
assert contains_value(None, 1) is False and contains_value(build_tree([1, 0]), 0) is True


# ---- 14 Count nodes with two children -------------------------------------------------------------------------------
# Approach: examine every node: one if both children exist, plus the counts of the two subtrees.
def count_two_child_nodes(root):
    if root is None:
        return 0
    here = 1 if root.left is not None and root.right is not None else 0
    return here + count_two_child_nodes(root.left) + count_two_child_nodes(root.right)


assert count_two_child_nodes(sample()) == 2 and count_two_child_nodes(build_tree([1, 2, None, 3])) == 0


# ---- 15 Count nodes at a depth -----------------------------------------------------------------------------------
# Approach: hand the REMAINING distance down the recursion. At distance 0 this node is on the level.
def count_at_depth(root, depth):
    if root is None:
        return 0
    if depth == 0:
        return 1
    return count_at_depth(root.left, depth - 1) + count_at_depth(root.right, depth - 1)


assert count_at_depth(sample(), 2) == 3 and count_at_depth(sample(), 4) == 0 and count_at_depth(sample(), 0) == 1


# ---- 16 Find the depth of a value -------------------------------------------------------------------------------
# Approach: carry the current depth down; a "not found" answer (-1) travels back up and the other side is tried.
def depth_of_value(root, target):
    def search(node, depth):
        if node is None:
            return -1
        if node.value == target:
            return depth
        found = search(node.left, depth + 1)
        return found if found != -1 else search(node.right, depth + 1)

    return search(root, 0)


assert depth_of_value(sample(), 7) == 3 and depth_of_value(sample(), 99) == -1 and depth_of_value(sample(), 1) == 0


# ---- 17 Fix the tree crash ---------------------------------------------------------------------------------------
# Approach: the recursion calls itself on children that may be None, so the function must answer 0 for None FIRST,
# before it touches node.value. (The crash was reading .value of None; Python says AttributeError.)
def sum_of_squares(root):
    if root is None:
        return 0
    return root.value * root.value + sum_of_squares(root.left) + sum_of_squares(root.right)


assert sum_of_squares(build_tree([1, 2, 3])) == 14 and sum_of_squares(None) == 0 and sum_of_squares(build_tree([-4])) == 16


# ---- 18 Collect the leaf values -------------------------------------------------------------------------------
# Approach: visit the left subtree before the right one, and record a node only when it has no children.
def leaf_values_left_to_right(root):
    values = []

    def walk(node):
        if node is None:
            return
        if node.left is None and node.right is None:
            values.append(node.value)
        walk(node.left)
        walk(node.right)

    walk(root)
    return values


assert leaf_values_left_to_right(sample()) == [4, 7, 6] and leaf_values_left_to_right(build_tree([9])) == [9]


# ---- 19 Is it a chain -------------------------------------------------------------------------------------
# Approach: a loop is enough: follow the only child; the moment a node has TWO children it is not a chain.
# (No recursion, so even 100000 nodes in a line is fine.)
def is_straight_chain(root):
    node = root
    while node is not None:
        if node.left is not None and node.right is not None:
            return False
        node = node.left if node.left is not None else node.right
    return True


assert is_straight_chain(build_tree([1, 2, None, 3])) is True and is_straight_chain(build_tree([1, None, 2, 3])) is True
assert is_straight_chain(build_tree([1, 2, 3])) is False and is_straight_chain(None) is True
long_chain = None
for value in range(100000):
    long_chain = TreeNode(value, long_chain)
assert is_straight_chain(long_chain) is True


# ---- 20 Perfect tree counts ------------------------------------------------------------------------------
# Approach: level d holds 2**d nodes, so a perfect tree of height h has 2**(h+1) - 1 nodes, 2**h leaves, and the
# rest (nodes - leaves) are internal.
def perfect_tree_counts(height):
    nodes = 2 ** (height + 1) - 1
    leaves = 2 ** height
    return {"nodes": nodes, "leaves": leaves, "internal": nodes - leaves}


assert perfect_tree_counts(3) == {"nodes": 15, "leaves": 8, "internal": 7}
assert perfect_tree_counts(0) == {"nodes": 1, "leaves": 1, "internal": 0}


# ---- 21 Mirror a tree ---------------------------------------------------------------------------------------
# Approach: mirror both subtrees and let them trade places at this node. The existing nodes are changed in place.
def mirror_tree(root):
    if root is None:
        return None
    root.left, root.right = mirror_tree(root.right), mirror_tree(root.left)
    return root


original = build_tree([1, 2, 3, 4, 5])
mirrored = mirror_tree(original)
assert mirrored is original and tree_to_level_array(mirrored) == [1, 3, 2, None, None, 5, 4] and mirror_tree(None) is None


# ---- 22 Same tree ---------------------------------------------------------------------------------------
# Approach: two trees are the same when both are empty, or both roots hold the same value and the left subtrees
# are the same and the right subtrees are the same. (Comparing the roots with `is` would compare identities.)
def is_identical_tree(tree_a, tree_b):
    if tree_a is None and tree_b is None:
        return True
    if tree_a is None or tree_b is None:
        return False
    return (
        tree_a.value == tree_b.value
        and is_identical_tree(tree_a.left, tree_b.left)
        and is_identical_tree(tree_a.right, tree_b.right)
    )


assert is_identical_tree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True
assert is_identical_tree(build_tree([1, 2]), build_tree([1, None, 2])) is False and is_identical_tree(None, None) is True
assert is_identical_tree(build_tree([1, 2, 3]), build_tree([1, 2, 4])) is False


# ---- 23 Symmetric tree ---------------------------------------------------------------------------------------
# Approach: compare the two halves "crossed": the OUTSIDE child of one half must match the outside child of the
# other (left.left with right.right), and the inside with the inside (left.right with right.left).
def is_symmetric_tree(root):
    def mirrors(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        return a.value == b.value and mirrors(a.left, b.right) and mirrors(a.right, b.left)

    return root is None or mirrors(root.left, root.right)


assert is_symmetric_tree(build_tree([1, 2, 2, 3, 4, 4, 3])) is True
assert is_symmetric_tree(build_tree([1, 2, 2, None, 3, None, 3])) is False
assert is_symmetric_tree(None) is True and is_symmetric_tree(build_tree([1])) is True


# ---- 24 Root-to-leaf paths ------------------------------------------------------------------------------
# Approach: carry the path built so far down to the children; when a node has no children, join the path with
# "->" and record it. Left before right gives the left-to-right order of the leaves.
def root_to_leaf_paths(root):
    paths = []

    def walk(node, path):
        if node is None:
            return
        path = path + [str(node.value)]
        if node.left is None and node.right is None:
            paths.append("->".join(path))
            return
        walk(node.left, path)
        walk(node.right, path)

    walk(root, [])
    return paths


assert root_to_leaf_paths(build_tree([1, 2, 3, None, 5])) == ["1->2->5", "1->3"]
assert root_to_leaf_paths(build_tree([7])) == ["7"] and root_to_leaf_paths(None) == []


# ---- 25 Path sum to a leaf ---------------------------------------------------------------------------------
# Approach: subtract each value from target on the way down; at a LEAF, the path works if exactly 0 is left (the
# leaf's own value equals what remains). Stopping at a node that still has children does not count.
def has_path_sum(root, target):
    if root is None:
        return False
    if root.left is None and root.right is None:
        return target == root.value
    remaining = target - root.value
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)


big = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
assert has_path_sum(big, 22) is True and has_path_sum(build_tree([1, 2]), 1) is False and has_path_sum(None, 0) is False
assert has_path_sum(big, 26) is True and has_path_sum(big, 5) is False


# ---- 26 Level-order values -----------------------------------------------------------------------------
# Approach: recursion dives down one branch first, so use a queue: take a node from the front, record it, add its
# children to the back.
def level_order_values(root):
    values = []
    if root is None:
        return values
    queue = deque([root])
    while queue:
        node = queue.popleft()
        values.append(node.value)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return values


assert level_order_values(sample()) == [1, 2, 3, 4, 5, 6, 7] and level_order_values(None) == []
assert level_order_values(build_tree([3, 9, 20, None, None, 15, 7])) == [3, 9, 20, 15, 7]


# ---- 27 Sum each level --------------------------------------------------------------------------------
# Approach: at the start of a round the queue holds exactly ONE level; take that many nodes, add their values
# and queue their children (they belong to the next round).
def level_sums(root):
    sums = []
    if root is None:
        return sums
    queue = deque([root])
    while queue:
        total = 0
        for _ in range(len(queue)):
            node = queue.popleft()
            total += node.value
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        sums.append(total)
    return sums


assert level_sums(sample()) == [1, 5, 15, 7] and level_sums(None) == []


# ---- 28 Preorder with a stack -----------------------------------------------------------------------------
# Approach: your own stack of nodes still to do. Pop one, record it, push its RIGHT child then its LEFT child so
# the left one is popped first. No recursion, so a chain of 100000 nodes is fine.
def preorder_using_stack(root):
    values = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        values.append(node.value)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return values


assert preorder_using_stack(sample()) == [1, 2, 4, 5, 7, 3, 6] and preorder_using_stack(None) == []
assert len(preorder_using_stack(long_chain)) == 100000


# ---- 29 Inorder with a stack ---------------------------------------------------------------------------
# Approach: dive left pushing every node you pass, pop one and record it, then move to its right child and dive
# left again. Stop as soon as you have `count` values (a loop can stop early; the recursive version cannot).
def first_inorder_values(root, count):
    values = []
    stack = []
    node = root
    while (node is not None or stack) and len(values) < count:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        values.append(node.value)
        node = node.right
    return values


assert first_inorder_values(sample(), 3) == [4, 2, 7] and first_inorder_values(build_tree([1, 2, 3]), 10) == [2, 1, 3]
assert first_inorder_values(sample(), 0) == [] and first_inorder_values(None, 5) == []


# ---- 30 Total size of a folder tree -------------------------------------------------------------------------
# Approach: a folder's total needs its children's totals first: its own size plus the total of every sub-folder.
def total_folder_size(folder):
    return folder["size"] + sum(total_folder_size(child) for child in folder["children"])


folders = {"name": "root", "size": 1, "children": [
    {"name": "a", "size": 2, "children": []},
    {"name": "b", "size": 3, "children": [{"name": "c", "size": 4, "children": []}]},
]}
assert total_folder_size(folders) == 10 and total_folder_size({"name": "empty", "size": 7, "children": []}) == 7


# ---- 31 Build from an index array ------------------------------------------------------------------------
# Approach: the node at index i has its children at 2i+1 and 2i+2; None means no node, and entries below a None
# are never reached. A recursive builder takes the index.
def build_from_index_array(values):
    def build(index):
        if index >= len(values) or values[index] is None:
            return None
        return TreeNode(values[index], build(2 * index + 1), build(2 * index + 2))

    return build(0)


assert tree_to_level_array(build_from_index_array([1, 2, 3, 4, None, 6])) == [1, 2, 3, 4, None, 6]
assert tree_to_level_array(build_from_index_array([1, None, 3, None, None, 6, 7])) == [1, None, 3, 6, 7]
assert build_from_index_array([]) is None


# ---- 32 Build from a level-order array ------------------------------------------------------------------
# Approach: children of a missing node are NOT listed, so positions give no arithmetic. Keep a queue of nodes
# waiting for children and hand the entries out two at a time: the next entry is the left child, then the right.
def build_from_level_order(values):
    if len(values) == 0 or values[0] is None:
        return None
    root = TreeNode(values[0])
    waiting = deque([root])
    index = 1
    while waiting and index < len(values):
        parent = waiting.popleft()
        if index < len(values) and values[index] is not None:
            parent.left = TreeNode(values[index])
            waiting.append(parent.left)
        index += 1
        if index < len(values) and values[index] is not None:
            parent.right = TreeNode(values[index])
            waiting.append(parent.right)
        index += 1
    return root


built = build_from_level_order([1, 2, 3, None, 4])
assert built.left.left is None and built.left.right.value == 4 and built.right.left is None
built = build_from_level_order([1, None, 3, 6, 7])
assert built.left is None and built.right.value == 3 and built.right.left.value == 6 and built.right.right.value == 7
assert build_from_level_order([]) is None and tree_to_level_array(build_from_level_order(SAMPLE)) == SAMPLE


# ---- 33 Postorder with a stack ---------------------------------------------------------------------------
# Approach: postorder (left, right, node) is the REVERSE of a "node, right, left" walk, and that walk is easy with
# a stack: pop a node, record it, push its left then its right. Reverse the record at the end.
def postorder_using_stack(root):
    values = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        values.append(node.value)
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    values.reverse()
    return values


assert postorder_using_stack(sample()) == [4, 7, 5, 2, 6, 3, 1] and postorder_using_stack(None) == []
assert postorder_using_stack(long_chain)[0] == 0 and len(postorder_using_stack(long_chain)) == 100000


# ---- 34 Right side view -------------------------------------------------------------------------------------
# Approach: level order again; from each level keep the LAST node. (The rightmost node of a level is not always a
# right child: a deeper node from the left shows through when the right side is shorter.)
def right_side_view(root):
    view = []
    if root is None:
        return view
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for position in range(level_size):
            node = queue.popleft()
            if position == level_size - 1:  # the last node of the level is the one you can see
                view.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return view


assert right_side_view(build_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
assert right_side_view(build_tree([1, 2, None, 4])) == [1, 2, 4] and right_side_view(None) == []


# ---- 35 Is the tree full ----------------------------------------------------------------------------------
# Approach: every node must have 0 or 2 children: a node with exactly one child fails, and so does any subtree.
def is_full_tree(root):
    if root is None:
        return True
    if (root.left is None) != (root.right is None):
        return False
    return is_full_tree(root.left) and is_full_tree(root.right)


assert is_full_tree(build_tree([1, 2, 3, 4, 5])) is True and is_full_tree(build_tree([1, 2, 3, 4])) is False
assert is_full_tree(None) is True and is_full_tree(build_tree([1])) is True


# ---- 36 Is the tree perfect ----------------------------------------------------------------------------
# Approach: a tree of height h has at most 2**(h+1) - 1 nodes (level d holds at most 2**d) and reaches it only
# when every level is full. So measure the height and the size and compare.
def is_perfect_tree(root):
    height = height_in_edges(root)
    return count_all_nodes(root) == 2 ** (height + 1) - 1


assert is_perfect_tree(build_tree([1, 2, 3, 4, 5, 6, 7])) is True and is_perfect_tree(build_tree([1, 2, 3, 4, 5, 6])) is False
assert is_perfect_tree(None) is True and is_perfect_tree(build_tree([1])) is True


# ---- 37 Minimum depth to a leaf ---------------------------------------------------------------------------
# Approach: a node with ONE child has no short path through its missing side (that side is not a leaf), so use
# only the child that exists. Leaf = 0, empty = -1.
def min_depth_to_leaf(root):
    if root is None:
        return -1
    if root.left is None and root.right is None:
        return 0
    if root.left is None:
        return 1 + min_depth_to_leaf(root.right)
    if root.right is None:
        return 1 + min_depth_to_leaf(root.left)
    return 1 + min(min_depth_to_leaf(root.left), min_depth_to_leaf(root.right))


assert min_depth_to_leaf(build_tree([3, 9, 20, None, None, 15, 7])) == 1
assert min_depth_to_leaf(build_tree([2, None, 3, None, 4, None, 5, None, 6])) == 4
assert min_depth_to_leaf(None) == -1 and min_depth_to_leaf(build_tree([1])) == 0


# ---- 38 Are they cousins -------------------------------------------------------------------------------
# Approach: walk the tree remembering each node's PARENT and DEPTH (level order). Cousins: same depth and not the
# very same parent node (compare parents with `is`).
def are_cousins(root, value_a, value_b):
    found = {}  # value -> (parent node, depth)
    queue = deque([(root, None, 0)])
    while queue:
        node, parent, depth = queue.popleft()
        if node.value == value_a or node.value == value_b:
            found[node.value] = (parent, depth)
        for child in (node.left, node.right):
            if child is not None:
                queue.append((child, node, depth + 1))
    parent_a, depth_a = found[value_a]
    parent_b, depth_b = found[value_b]
    return depth_a == depth_b and parent_a is not parent_b


assert are_cousins(build_tree([1, 2, 3, None, 4, None, 5]), 4, 5) is True
assert are_cousins(build_tree([1, 2, 3, 4, 5]), 4, 5) is False and are_cousins(build_tree([1, 2, 3, 4]), 4, 3) is False


# ---- 39 Count the recursive calls ----------------------------------------------------------------------
# Approach: a recursive walk that counts how often it is called, calls on None included. Every node is called
# once, and each of the n nodes makes two calls on its children, so the total is 2n + 1.
def count_traversal_calls(root):
    calls = 0

    def walk(node):
        nonlocal calls
        calls += 1
        if node is None:
            return
        walk(node.left)
        walk(node.right)

    walk(root)
    return calls


assert count_traversal_calls(build_tree([1, 2, 3])) == 7 and count_traversal_calls(None) == 1
assert count_traversal_calls(sample()) == 2 * 7 + 1


# ---- 40 Draw the outline ---------------------------------------------------------------------------------
# Approach: a preorder walk (parent before children) that carries the depth: two spaces of indent per level.
def outline_lines(root):
    lines = []

    def walk(node, depth):
        lines.append("  " * depth + node["name"])
        for child in node["children"]:
            walk(child, depth + 1)

    walk(root, 0)
    return lines


assert outline_lines({"name": "docs", "children": [
    {"name": "notes", "children": []},
    {"name": "photos", "children": [{"name": "trip", "children": []}]},
]}) == ["docs", "  notes", "  photos", "    trip"]
assert outline_lines({"name": "x", "children": []}) == ["x"]


# ---- 41 Is the tree complete ----------------------------------------------------------------------------
# Approach: walk in level order INCLUDING the empty child slots. Once an empty slot has been seen, every slot
# after it must be empty too; a node after a gap means the last level is not filled from the left.
def is_complete_tree(root):
    queue = deque([root])
    seen_gap = False
    while queue:
        node = queue.popleft()
        if node is None:
            seen_gap = True
        else:
            if seen_gap:
                return False
            queue.append(node.left)
            queue.append(node.right)
    return True


assert is_complete_tree(build_tree([1, 2, 3, 4, 5, 6])) is True and is_complete_tree(build_tree([1, 2, 3, 4, None, 6])) is False
assert is_complete_tree(None) is True and is_complete_tree(build_tree([1, None, 2])) is False


# ---- 42 Count nodes of a complete tree ------------------------------------------------------------------
# Approach: measure the leftmost and the rightmost path. Equal lengths: the subtree is PERFECT, so it has
# 2**(h+1) - 1 nodes and none need visiting. Otherwise count this node plus its two subtrees. Far fewer than n visits.
def count_complete_tree_nodes(root):
    if root is None:
        return 0
    left_height = 0
    node = root
    while node.left is not None:
        left_height += 1
        node = node.left
    right_height = 0
    node = root
    while node.right is not None:
        right_height += 1
        node = node.right
    if left_height == right_height:
        return 2 ** (left_height + 1) - 1
    return 1 + count_complete_tree_nodes(root.left) + count_complete_tree_nodes(root.right)


assert count_complete_tree_nodes(build_tree([1, 2, 3, 4, 5, 6])) == 6 and count_complete_tree_nodes(build_tree([1])) == 1
assert count_complete_tree_nodes(None) == 0 and count_complete_tree_nodes(build_tree(list(range(1, 100001)))) == 100000


# ---- 43 Diameter of a tree ---------------------------------------------------------------------------------
# Approach: the longest path that BENDS at a node goes down the taller left branch and the taller right branch:
# left_height + right_height + 2 edges (the edge to each child counts; an empty side is -1, so it adds 0). Take
# the best over all nodes while computing heights.
def tree_diameter(root):
    best = 0

    def height(node):
        nonlocal best
        if node is None:
            return -1
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right + 2)
        return 1 + max(left, right)

    height(root)
    return best


assert tree_diameter(build_tree([1, 2, 3, 4, 5])) == 3 and tree_diameter(build_tree([1, 2, None, 3, 4, 5, None, None, 6])) == 4
assert tree_diameter(None) == 0 and tree_diameter(build_tree([1])) == 0


# ---- 44 Is it a subtree ----------------------------------------------------------------------------------
# Approach: try every node of `root` as the start of a match; a match needs the SAME tree below it (use the
# "same tree" check of problem 22), not just an equal top. The empty `sub` is a subtree of anything.
def is_subtree_of(root, sub):
    if sub is None:
        return True
    if root is None:
        return False
    return is_identical_tree(root, sub) or is_subtree_of(root.left, sub) or is_subtree_of(root.right, sub)


assert is_subtree_of(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) is True
assert is_subtree_of(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])) is False
assert is_subtree_of(build_tree([1]), None) is True and is_subtree_of(None, build_tree([1])) is False


# ---- 45 Lowest common ancestor of two values -------------------------------------------------------------
# Approach: search both sides. A node that IS one of the values answers with itself (a node is its own
# descendant). If the two sides both found something, this node is the lowest common ancestor; otherwise the
# answer is whichever side found one.
def lowest_common_ancestor(root, value_a, value_b):
    if root is None or root.value == value_a or root.value == value_b:
        return root
    from_left = lowest_common_ancestor(root.left, value_a, value_b)
    from_right = lowest_common_ancestor(root.right, value_a, value_b)
    if from_left is not None and from_right is not None:
        return root
    return from_left if from_left is not None else from_right


lca_tree = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
assert lowest_common_ancestor(lca_tree, 5, 1) is lca_tree and lowest_common_ancestor(lca_tree, 5, 1).value == 3
assert lowest_common_ancestor(lca_tree, 5, 4) is lca_tree.left and lowest_common_ancestor(lca_tree, 6, 4).value == 5
assert lowest_common_ancestor(lca_tree, 7, 8).value == 3


# ---- 46 Build from preorder and inorder -------------------------------------------------------------------
# Approach: the FIRST preorder value is the root. In the inorder list, what is left of it is the left subtree and
# what is right of it the right subtree. A dict value -> inorder position makes finding the root O(1); preorder
# is consumed in order, left subtree first.
def build_from_pre_and_in(preorder, inorder):
    position = {value: index for index, value in enumerate(inorder)}
    next_root = 0

    def build(low, high):  # builds from inorder[low:high]
        nonlocal next_root
        if low >= high:
            return None
        value = preorder[next_root]
        next_root += 1
        node = TreeNode(value)
        middle = position[value]
        node.left = build(low, middle)
        node.right = build(middle + 1, high)
        return node

    return build(0, len(inorder))


assert tree_to_level_array(build_from_pre_and_in([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
assert tree_to_level_array(build_from_pre_and_in([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3] and build_from_pre_and_in([], []) is None


# ---- 47 Serialize and deserialize -------------------------------------------------------------------------
# Approach: preorder, comma separated, "#" for a missing child: the markers make the shape unambiguous. To read
# it back, take tokens one at a time: "#" is an empty tree, otherwise a node whose left subtree is read next and
# then its right subtree.
def serialize_tree(root):
    parts = []

    def walk(node):
        if node is None:
            parts.append("#")
            return
        parts.append(str(node.value))
        walk(node.left)
        walk(node.right)

    walk(root)
    return ",".join(parts)


def deserialize_tree(text):
    tokens = iter(text.split(","))

    def read():
        token = next(tokens)
        if token == "#":
            return None
        node = TreeNode(int(token))
        node.left = read()
        node.right = read()
        return node

    return read()


assert serialize_tree(build_tree([1, 2, 3])) == "1,2,#,#,3,#,#" and serialize_tree(None) == "#"
assert tree_to_level_array(deserialize_tree("1,2,#,#,3,#,#")) == [1, 2, 3] and deserialize_tree("#") is None
negative = build_tree([-5, 0, 12, None, -3])
assert tree_to_level_array(deserialize_tree(serialize_tree(negative))) == [-5, 0, 12, None, -3]


# ---- 48 Flatten to a right chain -------------------------------------------------------------------------
# Approach: work in place with a loop (the tree may be very tall). At each node that has a left subtree: find the
# rightmost node of that left subtree, hang the node's right subtree off it, then move the left subtree to the
# right and clear the left. Moving on to .right then follows preorder.
def flatten_to_chain(root):
    node = root
    while node is not None:
        if node.left is not None:
            rightmost = node.left
            while rightmost.right is not None:
                rightmost = rightmost.right
            rightmost.right = node.right
            node.right = node.left
            node.left = None
        node = node.right
    return root


flat_source = build_tree([1, 2, 5, 3, 4, None, 6])
flat = flatten_to_chain(flat_source)
assert flat is flat_source and tree_to_level_array(flat) == [1, None, 2, None, 3, None, 4, None, 5, None, 6]
assert flatten_to_chain(None) is None
deep = None
for value in range(100000, 0, -1):
    deep = TreeNode(value, deep)  # a chain going LEFT, 1 at the top
walker = flatten_to_chain(deep)
count, expected = 0, 1
while walker is not None:
    assert walker.value == expected and walker.left is None
    expected += 1
    count += 1
    walker = walker.right
assert count == 100000


# ---- 49 Maximum path sum ---------------------------------------------------------------------------------
# Approach: each node reports the best sum of a path that starts at it and goes DOWN one branch (a negative
# branch is worth 0: leave it out). The best path BENDING at a node is value + both branch gains; keep the best
# of those over all nodes.
def max_path_sum(root):
    best = root.value

    def gain(node):
        nonlocal best
        if node is None:
            return 0
        left = max(0, gain(node.left))
        right = max(0, gain(node.right))
        best = max(best, node.value + left + right)
        return node.value + max(left, right)

    gain(root)
    return best


assert max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42 and max_path_sum(build_tree([-3])) == -3
assert max_path_sum(build_tree([2, -1])) == 2 and max_path_sum(build_tree([-2, -1, -3])) == -1


# ---- 50 Design a binary tree class ----------------------------------------------------------------------
# Approach: add finds the first free position in LEVEL ORDER (first node missing a left child, else a right
# child) so the tree fills without gaps; a count kept by add makes size O(1).
class BinaryTree:
    def __init__(self):
        self.root = None
        self.count = 0

    def add(self, value):
        node = TreeNode(value)
        self.count += 1
        if self.root is None:
            self.root = node
            return
        queue = deque([self.root])
        while queue:
            parent = queue.popleft()
            if parent.left is None:
                parent.left = node
                return
            if parent.right is None:
                parent.right = node
                return
            queue.append(parent.left)
            queue.append(parent.right)

    def size(self):
        return self.count

    def height(self):
        return height_in_edges(self.root)

    def contains(self, value):
        return contains_value(self.root, value)

    def to_level_order(self):
        return level_order_values(self.root)


binary_tree = BinaryTree()
for value in (1, 2, 3, 4):
    binary_tree.add(value)
assert binary_tree.size() == 4 and binary_tree.height() == 2 and binary_tree.contains(3) is True
assert binary_tree.to_level_order() == [1, 2, 3, 4] and BinaryTree().height() == -1 and BinaryTree().to_level_order() == []
assert BinaryTree().size() == 0 and BinaryTree().contains(1) is False and binary_tree.contains(9) is False
for value in range(5, 40):
    binary_tree.add(value)
assert binary_tree.to_level_order() == list(range(1, 40)) and binary_tree.height() == 5 and is_complete_tree(binary_tree.root)


print("OK")
