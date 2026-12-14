"""
DSA IN PYTHON 6: weighted graphs: shortest paths, spanning trees, cycles, components, coloring

Run it:   python3 06_weighted_graphs_and_graph_algorithms.py

Lesson 3 covered BFS, DFS, topological sort and a first Dijkstra. This lesson is the toolbox that
real graph problems (maps, networks, dependencies, schedules) pull from.

WHICH ALGORITHM?  Ask what the question is, then what the edges look like.
  shortest path, no weights ................ BFS                       O(V + E)
  shortest path, weights 0 or 1 ............ 0-1 BFS (a deque)         O(V + E)
  shortest path, weights >= 0 .............. Dijkstra (a heap)         O((V + E) log V)
  shortest path, weights may be negative ... Bellman-Ford              O(V * E)   (also finds negative cycles)
  shortest path between EVERY pair ......... Floyd-Warshall            O(V^3)     (small graphs only)
  cheapest way to connect everything ....... Kruskal or Prim (MST)     O(E log E)
  "can a cycle happen?" in a directed graph  three-colour DFS / Kahn   O(V + E)
  "which nodes are mutually reachable?" .... strongly connected comps  O(V + E)
  "can I split nodes into two teams?" ...... bipartite check (BFS)     O(V + E)

Graphs here are given as a node count n (nodes are 0 .. n-1) and a list of edges (u, v, weight).
"""
import heapq
import itertools
import random
from collections import deque

INF = float("inf")


def adjacency(n, edges, directed=True):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        if not directed:
            adj[v].append((u, w))
    return adj


# ---- shortest paths -----------------------------------------------------------------------
def dijkstra(n, edges, start):
    """Always settle the closest unsettled node. Needs weights >= 0 (a negative edge breaks the
    'closest is final' promise). Returns (distance list, parent list) so a path can be rebuilt."""
    adj = adjacency(n, edges)
    dist, parent = [INF] * n, [-1] * n
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:  # a stale entry: a shorter way to u was found after this was pushed
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v], parent[v] = d + w, u
                heapq.heappush(heap, (d + w, v))
    return dist, parent


def path_to(parent, target):
    path = []
    while target != -1:
        path.append(target)
        target = parent[target]
    return path[::-1]


def zero_one_bfs(n, edges, start):
    """Weights are only 0 or 1: push 0-edges to the FRONT of the deque, 1-edges to the back."""
    adj = adjacency(n, edges)
    dist = [INF] * n
    dist[start] = 0
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    queue.appendleft(v)
                else:
                    queue.append(v)
    return dist


def bellman_ford(n, edges, start):
    """Relax every edge n-1 times. If anything can STILL improve, a negative cycle exists
    (you could loop forever making the path shorter), so there is no answer: return None."""
    dist = [INF] * n
    dist[start] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return None
    return dist


def floyd_warshall(n, edges):
    """dist[i][j] using only nodes 0..k as stops, growing k. Three loops, k MUST be the outer one."""
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


# ---- minimum spanning tree ----------------------------------------------------------------
def kruskal(n, edges):
    """Take edges cheapest first, skip any that would close a cycle (union-find tells us)."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    total, chosen = 0, []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
            chosen.append((u, v, w))
    return (total, chosen) if len(chosen) == n - 1 else None  # None: the graph is not connected


def prim(n, edges):
    """Grow one tree from node 0, always adding the cheapest edge that leaves it."""
    adj = adjacency(n, edges, directed=False)
    seen, heap, total, count = [False] * n, [(0, 0)], 0, 0
    while heap:
        w, u = heapq.heappop(heap)
        if seen[u]:
            continue
        seen[u] = True
        total += w
        count += 1
        for v, weight in adj[u]:
            if not seen[v]:
                heapq.heappush(heap, (weight, v))
    return total if count == n else None


# ---- cycles, ordering, components, coloring -----------------------------------------------
def has_cycle(n, edges):
    """Directed graph. Three colours: 0 not seen, 1 on the current DFS path, 2 finished.
    Meeting a node that is on the current path means we walked in a circle."""
    adj = adjacency(n, [(u, v, 1) for u, v in edges])
    colour = [0] * n

    def visit(u):
        colour[u] = 1
        for v, _ in adj[u]:
            if colour[v] == 1 or (colour[v] == 0 and visit(v)):
                return True
        colour[u] = 2
        return False

    return any(colour[u] == 0 and visit(u) for u in range(n))


def topological_order(n, edges):
    """Kahn's algorithm: repeatedly take a node with no unmet prerequisites. None if there is a cycle."""
    adj = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indegree[v] += 1
    ready = deque(u for u in range(n) if indegree[u] == 0)
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                ready.append(v)
    return order if len(order) == n else None


def strongly_connected_components(n, edges):
    """Kosaraju: DFS and note the finishing order, then DFS the REVERSED graph in reverse finishing
    order. Each tree of that second pass is one component. (Recursion is fine for small graphs;
    for 100,000 nodes you would write the DFS with an explicit stack.)"""
    forward, backward = [[] for _ in range(n)], [[] for _ in range(n)]
    for u, v in edges:
        forward[u].append(v)
        backward[v].append(u)
    order, seen = [], [False] * n

    def first_pass(u):
        seen[u] = True
        for v in forward[u]:
            if not seen[v]:
                first_pass(v)
        order.append(u)

    for u in range(n):
        if not seen[u]:
            first_pass(u)
    component = [-1] * n

    def second_pass(u, label):
        component[u] = label
        for v in backward[u]:
            if component[v] == -1:
                second_pass(v, label)

    label = 0
    for u in reversed(order):
        if component[u] == -1:
            second_pass(u, label)
            label += 1
    return component


def is_bipartite(n, edges):
    """Can the nodes be split into two teams so every edge joins different teams? BFS-colour 0/1;
    an edge between two nodes of the same colour (an odd cycle) means no."""
    adj = adjacency(n, [(u, v, 1) for u, v in edges], directed=False)
    colour = [-1] * n
    for start in range(n):
        if colour[start] != -1:
            continue
        colour[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v, _ in adj[u]:
                if colour[v] == -1:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return False
    return True


# ---- tests: every algorithm is compared with a slow, obviously correct version -------------
def random_edges(rng, n, count, low, high):
    return [(rng.randrange(n), rng.randrange(n), rng.randint(low, high)) for _ in range(count)]


def brute_force_mst_total(n, edges):
    best = None
    for pick in itertools.combinations(edges, n - 1):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        ok = True
        for u, v, _ in pick:
            ru, rv = find(u), find(v)
            if ru == rv:
                ok = False
                break
            parent[ru] = rv
        if ok and (best is None or sum(e[2] for e in pick) < best):
            best = sum(e[2] for e in pick)
    return best


def reachability(n, edges):
    """Boolean closure: reach[u][v] is True when at least one edge path leads from u to v."""
    reach = [[False] * n for _ in range(n)]
    for u, v in edges:
        reach[u][v] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return reach


def test_all():
    rng = random.Random(11)

    # shortest paths agree with each other on random graphs with no negative weights
    for _ in range(60):
        n = rng.randint(1, 7)
        edges = random_edges(rng, n, rng.randint(0, 14), 0, 9)
        every_pair = floyd_warshall(n, edges)
        for s in range(n):
            dist, _ = dijkstra(n, edges, s)
            assert dist == bellman_ford(n, edges, s) == every_pair[s]
    for _ in range(40):
        n = rng.randint(1, 7)
        edges = random_edges(rng, n, rng.randint(0, 14), 0, 1)
        assert zero_one_bfs(n, edges, 0) == dijkstra(n, edges, 0)[0]

    edges = [(0, 1, 7), (0, 2, 9), (0, 5, 14), (1, 2, 10), (1, 3, 15), (2, 3, 11), (2, 5, 2), (3, 4, 6), (5, 4, 9)]
    dist, parent = dijkstra(6, edges, 0)
    assert dist == [0, 7, 9, 20, 20, 11] and path_to(parent, 4) == [0, 2, 5, 4]
    assert dijkstra(3, [(0, 1, 1)], 0)[0] == [0, 1, INF]  # unreachable stays at infinity

    # negative edges: Bellman-Ford copes, and it notices a negative cycle
    assert bellman_ford(3, [(0, 1, 4), (0, 2, 5), (1, 2, -3)], 0) == [0, 4, 1]
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -1), (2, 1, -1)], 0) is None

    # minimum spanning tree: Kruskal and Prim match the brute-force minimum
    for _ in range(50):
        n = rng.randint(2, 6)
        tree = [(i, rng.randrange(i), rng.randint(1, 9)) for i in range(1, n)]  # makes it connected
        edges = tree + random_edges(rng, n, rng.randint(0, 5), 1, 9)
        edges = [e for e in edges if e[0] != e[1]]
        expected = brute_force_mst_total(n, edges)
        assert kruskal(n, edges)[0] == prim(n, edges) == expected
    assert kruskal(4, [(0, 1, 1), (2, 3, 1)]) is None and prim(4, [(0, 1, 1), (2, 3, 1)]) is None

    # cycles, ordering, components, coloring vs reachability / brute force
    for _ in range(80):
        n = rng.randint(1, 7)
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 10))]
        reach = reachability(n, pairs)
        assert has_cycle(n, pairs) == any(reach[u][u] for u in range(n))
        order = topological_order(n, pairs)
        assert (order is None) == has_cycle(n, pairs)
        if order:
            position = {node: i for i, node in enumerate(order)}
            assert all(position[u] < position[v] for u, v in pairs)
        comp = strongly_connected_components(n, pairs)
        for u in range(n):
            for v in range(n):
                together = u == v or (reach[u][v] and reach[v][u])
                assert (comp[u] == comp[v]) == together
        brute_bipartite = any(all(((mask >> u) & 1) != ((mask >> v) & 1) for u, v in pairs) for mask in range(1 << n))
        assert is_bipartite(n, pairs) == brute_bipartite
    assert is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) and not is_bipartite(3, [(0, 1), (1, 2), (2, 0)])


EXERCISES = """
1. Print the actual cheapest route (not just its length) with Floyd-Warshall (keep a 'next' table).
2. Network delay time (LeetCode 743) with Dijkstra. Cheapest flights within K stops with Bellman-Ford.
3. Find the 'bridges' and 'articulation points' of an undirected graph (Tarjan's low-link idea).
4. Course schedule II: return a valid order, or [] if there is a cycle (you wrote topological_order).
5. Replace the recursion in strongly_connected_components with an explicit stack.
6. A* search: Dijkstra plus a heuristic. Use it on a grid and compare how many cells each one visits.
"""

if __name__ == "__main__":
    test_all()
    print("OK")
