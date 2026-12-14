"""
DSA IN PYTHON 3: binary trees, BST, heaps, graphs (BFS, DFS, topological sort, Dijkstra)

Run it:   python3 03_trees_heaps_graphs.py

MENTAL MODELS
  tree   -> nodes with children; most tree code is "solve left, solve right, combine" (recursion)
  heap   -> always hands you the smallest item first; Python's heapq is a MIN-heap
            (negate numbers to get a max-heap)
  graph  -> an adjacency list: dict mapping node -> list of neighbours
  BFS    -> explores level by level with a queue; finds the fewest-edges path
  DFS    -> dives deep with recursion or a stack; good for "can I reach it?" and components
"""
import heapq
from collections import Counter, defaultdict, deque


# ---- binary tree ------------------------------------------------------------------------
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def max_depth(node):
    return 0 if node is None else 1 + max(max_depth(node.left), max_depth(node.right))


def inorder(node):  # left, node, right  -> a BST comes out SORTED
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


def level_order(root):  # BFS: process one whole level per outer loop turn
    out, queue = [], deque([root] if root else [])
    while queue:
        out.append([])
        for _ in range(len(queue)):
            node = queue.popleft()
            out[-1].append(node.val)
            queue.extend(c for c in (node.left, node.right) if c)
    return out


def is_valid_bst(node, low=float("-inf"), high=float("inf")):  # carry the allowed range down
    if node is None:
        return True
    if not low < node.val < high:
        return False
    return is_valid_bst(node.left, low, node.val) and is_valid_bst(node.right, node.val, high)


def bst_insert(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    else:
        root.right = bst_insert(root.right, val)
    return root


def lowest_common_ancestor(root, p, q):  # in a BST, the split point of p and q
    while root:
        if p < root.val and q < root.val:
            root = root.left
        elif p > root.val and q > root.val:
            root = root.right
        else:
            return root.val


# ---- heap -------------------------------------------------------------------------------
def k_largest(nums, k):  # keep a min-heap of size k: O(n log k)
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)  # drop the smallest, so the k biggest remain
    return sorted(heap, reverse=True)


def top_k_frequent(nums, k):
    return [v for v, _ in Counter(nums).most_common(k)]


def merge_k_sorted(lists):  # heap holds the current front item of every list
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)  # O(n)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out


# ---- graphs -----------------------------------------------------------------------------
def build_graph(edges, directed=False):
    g = defaultdict(list)
    for a, b in edges:
        g[a].append(b)
        if not directed:
            g[b].append(a)
    return g


def bfs_shortest_path_len(graph, start, goal):  # fewest edges
    seen, queue = {start}, deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        if node == goal:
            return dist
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)  # mark when ENQUEUED, not when popped, to avoid duplicates
                queue.append((nxt, dist + 1))
    return -1


def count_components(n, edges):  # DFS flood-fill over nodes 0..n-1
    graph, seen, count = build_graph(edges), set(), 0

    def dfs(node):
        seen.add(node)
        for nxt in graph[node]:
            if nxt not in seen:
                dfs(nxt)

    for node in range(n):
        if node not in seen:
            count += 1
            dfs(node)
    return count


def num_islands(grid):  # a grid is an implicit graph; sink each island as we find it
    rows, cols, count = len(grid), len(grid[0]), 0

    def sink(r, c):
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1":
            grid[r][c] = "0"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                sink(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count


def topological_order(n, prerequisites):  # Kahn's algorithm; [] means a cycle exists
    graph, indegree = defaultdict(list), [0] * n
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == n else []


def dijkstra(graph, source):  # shortest weighted paths, non-negative weights, O((V+E) log V)
    dist = {source: 0}
    heap = [(0, source)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float("inf")):
            continue  # stale entry: a shorter route was already found
        for nxt, w in graph[node]:
            nd = d + w
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return dist


def test_all():
    root = None
    for v in (5, 3, 8, 1, 4, 7, 9):
        root = bst_insert(root, v)
    assert inorder(root) == [1, 3, 4, 5, 7, 8, 9] and max_depth(root) == 3
    assert level_order(root) == [[5], [3, 8], [1, 4, 7, 9]]
    assert is_valid_bst(root)
    root.left.right.val = 99  # break the BST rule on purpose
    assert not is_valid_bst(root)
    assert lowest_common_ancestor(bst_insert(bst_insert(bst_insert(None, 6), 2), 8), 2, 8) == 6

    assert k_largest([3, 2, 1, 5, 6, 4], 2) == [6, 5]
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]

    g = build_graph([("a", "b"), ("b", "c"), ("a", "d"), ("d", "c"), ("c", "e")])
    assert bfs_shortest_path_len(g, "a", "e") == 3 and bfs_shortest_path_len(g, "a", "zzz") == -1
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    grid = [list("11000"), list("11000"), list("00100"), list("00011")]
    assert num_islands(grid) == 3
    assert topological_order(4, [(1, 0), (2, 1), (3, 2)]) == [0, 1, 2, 3]
    assert topological_order(2, [(0, 1), (1, 0)]) == []  # cycle
    wg = defaultdict(list, {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []})
    assert dijkstra(wg, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}


EXERCISES = """
1. Invert a binary tree. 2. Diameter of a binary tree. 3. Kth smallest element in a BST.
4. Serialize and deserialize a binary tree. 5. Find the median of a data stream with two heaps.
6. Clone a graph. 7. Rotting oranges (multi-source BFS). 8. Detect a cycle in a directed graph.
9. Implement union-find (disjoint set) with path compression and use it for connected components.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
