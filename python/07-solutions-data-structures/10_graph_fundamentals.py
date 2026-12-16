"""
PYTHON SOLUTIONS: Graph Fundamentals (all 50 practice problems)

JavaScript course, Phase 5, topic 10. The problems are in 05-data-structures/10-graph-fundamentals/problems.md.

Solve them in JavaScript or in Python, your choice: the ideas are identical. Try each problem yourself FIRST.
Then come here to compare. Every solution has the approach in a line or two, the code, and `assert` lines copied
from the problem's own examples, so the whole file checks itself and prints OK last.

Names: camelCase in the problem becomes snake_case here (isDirected -> is_directed). `from` is a Python keyword,
so a parameter called `from` becomes `from_`. undefined -> None, arrays -> lists, objects -> dicts, Map -> dict
(a Python dict also remembers insertion order, which the problems rely on), throw Error -> raise ValueError.

Graph classes: the `Graph` class below is the kit of the problems. It already holds the answers to Problems 22
(add_edge), 23 (edge_count), 26 (remove_edge) and 27 (remove_vertex); each of those problems has its own section
further down with the approach and the checks. Problem 50 builds a second version with a running edge counter;
here it is called GraphWithCounter so that it does not replace this one.
"""


# ---- The Graph kit (plus the answers to Problems 22, 23, 26 and 27) -------------------------------------
class Graph:
    def __init__(self, is_directed=False):
        self.is_directed = is_directed
        self.adjacency = {}  # vertex -> {neighbour: weight}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency:
            self.adjacency[vertex] = {}

    def add_edge(self, from_, to, weight=1):  # Problem 22
        if from_ == to:
            raise ValueError("self-loops are not allowed: " + str(from_))
        self.add_vertex(from_)
        self.add_vertex(to)
        self.adjacency[from_][to] = weight  # an existing edge only gets a new weight
        if not self.is_directed:
            self.adjacency[to][from_] = weight  # an undirected edge is stored in both places

    def has_vertex(self, vertex):
        return vertex in self.adjacency

    def has_edge(self, from_, to):
        return self.has_vertex(from_) and to in self.adjacency[from_]

    def weight(self, from_, to):
        return self.adjacency[from_][to] if self.has_edge(from_, to) else None

    def neighbors(self, vertex):
        return list(self.adjacency[vertex]) if self.has_vertex(vertex) else []

    def degree(self, vertex):
        # for a directed graph this is the out-degree (arrows leaving the vertex)
        return len(self.adjacency[vertex]) if self.has_vertex(vertex) else 0

    def in_degree(self, vertex):
        return sum(1 for neighbour_map in self.adjacency.values() if vertex in neighbour_map)

    def vertices(self):
        return list(self.adjacency)

    def vertex_count(self):
        return len(self.adjacency)

    def edge_count(self):  # Problem 23
        entries = sum(len(neighbour_map) for neighbour_map in self.adjacency.values())
        return entries if self.is_directed else entries // 2  # an undirected edge was stored twice

    def remove_edge(self, from_, to):  # Problem 26
        if not self.has_edge(from_, to):
            return False
        del self.adjacency[from_][to]
        if not self.is_directed:
            del self.adjacency[to][from_]
        return True

    def remove_vertex(self, vertex):  # Problem 27
        if vertex not in self.adjacency:
            return False
        del self.adjacency[vertex]
        for neighbour_map in self.adjacency.values():  # also the arrows that point AT the vertex
            neighbour_map.pop(vertex, None)
        return True


# ---- 01 Count vertices and edges --------------------------------------------------------------------------
# Approach: the distinct vertices are the distinct items inside the pairs (a set); the edges are the pairs.
# A vertex in no pair is invisible, which is why graphs usually travel with a vertex count as well.
def describe_edge_list(edges):
    seen = set()
    for a, b in edges:
        seen.add(a)
        seen.add(b)
    return {"vertices": len(seen), "edges": len(edges)}


assert describe_edge_list([[0, 1], [1, 2], [0, 2]]) == {"vertices": 3, "edges": 3}
assert describe_edge_list([]) == {"vertices": 0, "edges": 0} and describe_edge_list([["a", "b"]]) == {"vertices": 2, "edges": 1}


# ---- 02 Neighbours of a vertex -------------------------------------------------------------------------
# Approach: copy the list (so the caller cannot damage the graph). A vertex outside 0 .. n - 1 has no neighbours;
# check the range yourself, because a Python negative index would silently count from the end.
def neighbors_of(adjacency, vertex):
    if 0 <= vertex < len(adjacency):
        return list(adjacency[vertex])
    return []


graph_lists = [[1, 2], [0], [0]]
assert neighbors_of(graph_lists, 0) == [1, 2] and neighbors_of(graph_lists, 3) == [] and neighbors_of(graph_lists, -1) == []
assert neighbors_of(graph_lists, 0) is not graph_lists[0]


# ---- 03 Edge check in a matrix --------------------------------------------------------------------------
# Approach: check both numbers are inside the matrix (negative numbers too), then read matrix[from][to]. In a
# directed graph the order of from and to matters.
def matrix_has_edge(matrix, from_, to):
    size = len(matrix)
    if not (0 <= from_ < size and 0 <= to < size):
        return False
    return matrix[from_][to] == 1


arrows = [[0, 1, 0],
          [0, 0, 1],
          [0, 0, 0]]
assert matrix_has_edge(arrows, 0, 1) is True and matrix_has_edge(arrows, 1, 0) is False
assert matrix_has_edge(arrows, 2, 5) is False and matrix_has_edge(arrows, -1, 0) is False and matrix_has_edge([], 0, 0) is False


# ---- 04 Edge check in an edge list ------------------------------------------------------------------------
# Approach: scan the pairs one by one (O(E)). [a, b] is the arrow a -> b; in an undirected graph it also stands for
# b -> a.
def edge_list_has_edge(edges, from_, to, is_directed):
    for a, b in edges:
        if a == from_ and b == to:
            return True
        if not is_directed and a == to and b == from_:
            return True
    return False


pairs = [[0, 1], [1, 2]]
assert edge_list_has_edge(pairs, 2, 1, False) is True and edge_list_has_edge(pairs, 2, 1, True) is False
assert edge_list_has_edge(pairs, 0, 2, False) is False and edge_list_has_edge(pairs, 1, 2, True) is True


# ---- 05 Degrees from an adjacency list -----------------------------------------------------------------------
# Approach: the degree of a vertex is the length of its neighbour list (the out-degree when directed).
def degrees_from_list(adjacency):
    return [len(neighbours) for neighbours in adjacency]


assert degrees_from_list([[1, 2], [0, 2], [0, 1, 3], [2], []]) == [2, 2, 3, 1, 0]
assert degrees_from_list([[1, 2], [2], []]) == [2, 1, 0] and degrees_from_list([]) == []


# ---- 06 Degrees from an edge list ------------------------------------------------------------------------
# Approach: start with a zero for every vertex (including those in no pair) and add 1 to BOTH ends of every edge.
def degrees_from_edges(vertex_count, edges):
    degrees = [0] * vertex_count
    for a, b in edges:
        degrees[a] += 1
        degrees[b] += 1
    return degrees


assert degrees_from_edges(5, [[0, 1], [0, 2], [1, 2], [2, 3]]) == [2, 2, 3, 1, 0]
assert degrees_from_edges(3, []) == [0, 0, 0] and degrees_from_edges(0, []) == []


# ---- 07 Out-degree and in-degree from a matrix ---------------------------------------------------------------
# Approach: the arrows leaving vertex v are the 1s in ROW v; the arrows arriving are the 1s in COLUMN v.
def degrees_from_matrix(matrix):
    size = len(matrix)
    outgoing = [sum(row) for row in matrix]
    incoming = [sum(matrix[row][column] for row in range(size)) for column in range(size)]
    return {"outgoing": outgoing, "incoming": incoming}


assert degrees_from_matrix([[0, 1, 1], [0, 0, 1], [0, 0, 0]]) == {"outgoing": [2, 1, 0], "incoming": [0, 1, 2]}
assert degrees_from_matrix([]) == {"outgoing": [], "incoming": []}


# ---- 08 Edges from degrees ------------------------------------------------------------------------------
# Approach: the handshake rule. Every undirected edge has two ends, so the degrees add up to exactly twice the edge
# count. An odd sum means no undirected graph can have those degrees.
def edges_from_degrees(degrees):
    total = sum(degrees)
    if total % 2 == 1:
        raise ValueError("the degree sum " + str(total) + " is odd")
    return total // 2


assert edges_from_degrees([2, 2, 3, 1, 0]) == 4 and edges_from_degrees([]) == 0
try:
    edges_from_degrees([1, 1, 1])
    raise AssertionError("expected an error for an odd sum")
except ValueError:
    pass


# ---- 09 Edge list to matrix ----------------------------------------------------------------------------
# Approach: a vertex_count x vertex_count grid of zeros (each row its OWN list: [[0] * n] * n would share one row),
# then set matrix[a][b] = 1, and matrix[b][a] too when the graph is undirected.
def edges_to_matrix(vertex_count, edges, is_directed):
    matrix = [[0] * vertex_count for _ in range(vertex_count)]
    for a, b in edges:
        matrix[a][b] = 1
        if not is_directed:
            matrix[b][a] = 1
    return matrix


assert edges_to_matrix(3, [[0, 1], [1, 2]], False) == [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
assert edges_to_matrix(3, [[0, 1], [1, 2]], True) == [[0, 1, 0], [0, 0, 1], [0, 0, 0]] and edges_to_matrix(0, [], False) == []


# ---- 10 Matrix to edge list ---------------------------------------------------------------------------
# Approach: directed: every 1 at row from, column to is the edge [from, to], scanned row by row. Undirected: the matrix
# is symmetric, so read only the cells ABOVE the diagonal (to > from) and list each edge once.
def matrix_to_edges(matrix, is_directed):
    edges = []
    for from_ in range(len(matrix)):
        for to in range(len(matrix)):
            if matrix[from_][to] == 1 and (is_directed or to > from_):
                edges.append([from_, to])
    return edges


assert matrix_to_edges([[0, 1, 1], [1, 0, 0], [1, 0, 0]], False) == [[0, 1], [0, 2]]
assert matrix_to_edges([[0, 1, 0], [0, 0, 1], [1, 0, 0]], True) == [[0, 1], [1, 2], [2, 0]] and matrix_to_edges([], True) == []


# ---- 11 Edge list to adjacency list --------------------------------------------------------------------
# Approach: one list per vertex; an edge [a, b] makes b a neighbour of a AND a a neighbour of b, in the order the
# edges mention them.
def edges_to_adjacency_list(vertex_count, edges):
    adjacency = [[] for _ in range(vertex_count)]
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    return adjacency


assert edges_to_adjacency_list(4, [[0, 1], [0, 2], [2, 3]]) == [[1, 2], [0], [0, 3], [2]]
assert edges_to_adjacency_list(3, []) == [[], [], []]


# ---- 12 Adjacency list to edge list ------------------------------------------------------------------
# Approach: every edge sits in two neighbour lists, so report it only where to > from. Go through the vertices in
# order, and through each list in its stored order.
def adjacency_list_to_edges(adjacency):
    edges = []
    for from_, neighbours in enumerate(adjacency):
        for to in neighbours:
            if to > from_:
                edges.append([from_, to])
    return edges


assert adjacency_list_to_edges([[1, 2], [0, 2], [0, 1, 3], [2], []]) == [[0, 1], [0, 2], [1, 2], [2, 3]]
assert adjacency_list_to_edges([[], []]) == []


# ---- 13 Adjacency list to matrix -------------------------------------------------------------------------
# Approach: for every vertex and every neighbour in its list set matrix[from][to] = 1. The list already holds both
# directions of an undirected edge, so one rule serves both kinds of graph.
def adjacency_list_to_matrix(adjacency):
    size = len(adjacency)
    matrix = [[0] * size for _ in range(size)]
    for from_, neighbours in enumerate(adjacency):
        for to in neighbours:
            matrix[from_][to] = 1
    return matrix


assert adjacency_list_to_matrix([[1, 2], [0], [0]]) == [[0, 1, 1], [1, 0, 0], [1, 0, 0]]
assert adjacency_list_to_matrix([[1], [2], []]) == [[0, 1, 0], [0, 0, 1], [0, 0, 0]]


# ---- 14 Matrix to adjacency list --------------------------------------------------------------------------
# Approach: the neighbours of `from` are the columns where its row holds a 1, in increasing order. Each row only
# describes edges leaving its vertex, so the same code works for directed and undirected graphs.
def matrix_to_adjacency_list(matrix):
    return [[to for to, cell in enumerate(row) if cell == 1] for row in matrix]


assert matrix_to_adjacency_list([[0, 1, 1], [1, 0, 0], [1, 0, 0]]) == [[1, 2], [0], [0]]
assert matrix_to_adjacency_list([[0, 1], [0, 0]]) == [[1], []] and matrix_to_adjacency_list([]) == []


# ---- 15 Weighted edge list to matrix -------------------------------------------------------------------
# Approach: store the weight in both cells; 0 means "no edge" (weights are at least 1). A pair that appears twice is
# simply overwritten, so the later weight wins.
def weighted_edges_to_matrix(vertex_count, edges):
    matrix = [[0] * vertex_count for _ in range(vertex_count)]
    for a, b, weight in edges:
        matrix[a][b] = weight
        matrix[b][a] = weight
    return matrix


assert weighted_edges_to_matrix(3, [[0, 1, 4], [1, 2, 7]]) == [[0, 4, 0], [4, 0, 7], [0, 7, 0]]
assert weighted_edges_to_matrix(3, [[0, 1, 4], [1, 0, 9]]) == [[0, 9, 0], [9, 0, 0], [0, 0, 0]]


# ---- 16 Find the isolated vertices --------------------------------------------------------------------
# Approach: an isolated vertex has degree 0, which is an empty neighbour list. List them in increasing order.
def find_isolated_vertices(adjacency):
    return [vertex for vertex, neighbours in enumerate(adjacency) if not neighbours]


assert find_isolated_vertices([[1], [0], [], [4], [3], []]) == [2, 5] and find_isolated_vertices([[1], [0]]) == []
assert find_isolated_vertices([]) == []


# ---- 17 Busiest vertex -------------------------------------------------------------------------------
# Approach: keep the best vertex so far and replace it only when another has a STRICTLY larger degree, so the
# smallest number wins every tie. An empty graph gives -1.
def busiest_vertex(adjacency):
    if not adjacency:
        return -1
    best = 0
    for vertex in range(1, len(adjacency)):
        if len(adjacency[vertex]) > len(adjacency[best]):
            best = vertex
    return best


assert busiest_vertex([[1, 2], [0, 2], [0, 1, 3], [2], []]) == 2 and busiest_vertex([[1], [0], [3], [2]]) == 0
assert busiest_vertex([]) == -1 and busiest_vertex([[]]) == 0


# ---- 18 Valid undirected matrix ----------------------------------------------------------------------------
# Approach: all four rules: (1) square, (2) every cell 0 or 1, (3) diagonal all 0, (4) symmetric. Check squareness
# first, so that the later reads cannot go outside a row.
def is_valid_undirected_matrix(matrix):
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        return False
    for row in range(size):
        for column in range(size):
            if matrix[row][column] not in (0, 1):
                return False
            if row == column and matrix[row][column] != 0:
                return False
            if matrix[row][column] != matrix[column][row]:
                return False
    return True


assert is_valid_undirected_matrix([[0, 1], [1, 0]]) is True and is_valid_undirected_matrix([[0, 1], [0, 0]]) is False
assert is_valid_undirected_matrix([[1]]) is False and is_valid_undirected_matrix([]) is True
assert is_valid_undirected_matrix([[0, 1, 0], [1, 0, 0]]) is False and is_valid_undirected_matrix([[0, 2], [2, 0]]) is False


# ---- 19 Is this a path? -------------------------------------------------------------------------------
# Approach: a path is a non-empty route of real vertices, no vertex twice, each joined to the next. For a directed graph
# the lists hold the arrows leaving each vertex, so the same check works.
def is_path(adjacency, route):
    if not route:
        return False
    if any(not 0 <= vertex < len(adjacency) for vertex in route):
        return False
    if len(set(route)) != len(route):
        return False
    return all(route[i + 1] in adjacency[route[i]] for i in range(len(route) - 1))


sample = [[1, 2], [0, 2], [0, 1, 3], [2], []]
assert is_path(sample, [0, 2, 3]) is True and is_path(sample, [0, 3]) is False and is_path(sample, [0, 1, 2, 0]) is False
assert is_path(sample, [4]) is True and is_path(sample, []) is False and is_path(sample, [9]) is False and is_path(sample, [-1]) is False


# ---- 20 Cost of a route ------------------------------------------------------------------------------
# Approach: add up matrix[a][b] for every step; a 0 means no road, so answer -1. A route of zero or one vertex costs 0.
def route_cost(matrix, route):
    total = 0
    for i in range(len(route) - 1):
        length = matrix[route[i]][route[i + 1]]
        if length == 0:
            return -1
        total += length
    return total


roads = [[0, 4, 0],
         [4, 0, 7],
         [0, 7, 0]]
assert route_cost(roads, [0, 1, 2]) == 11 and route_cost(roads, [0, 2]) == -1 and route_cost(roads, [1]) == 0 and route_cost(roads, []) == 0


# ---- 21 Is this a cycle? ---------------------------------------------------------------------------------
# Approach: first and last vertex are the same; apart from that repeat no vertex may appear twice; at least three
# DIFFERENT vertices (so at least 4 items: [0, 1, 0] only walks back along one edge); every step is an edge.
def is_cycle(adjacency, route):
    if len(route) < 4 or route[0] != route[-1]:
        return False
    body = route[:-1]
    if any(not 0 <= vertex < len(adjacency) for vertex in body):
        return False
    if len(set(body)) != len(body):
        return False
    return all(route[i + 1] in adjacency[route[i]] for i in range(len(route) - 1))


assert is_cycle(sample, [0, 1, 2, 0]) is True and is_cycle(sample, [0, 1, 0]) is False and is_cycle(sample, [0, 2, 3, 2, 0]) is False
assert is_cycle(sample, [0, 1, 2, 3]) is False and is_cycle(sample, []) is False and is_cycle(sample, [0, 1, 3, 0]) is False


# ---- 22 Add edges to a graph ----------------------------------------------------------------------------
# Approach: (the code is Graph.add_edge above.) Reject a self-loop; create either vertex if new; store from -> to and,
# when the graph is undirected, also to -> from. Because each neighbour map is a dict, adding an existing edge only
# REPLACES its weight; it never creates a second neighbour.
graph = Graph()
graph.add_edge("A", "B", 4)
assert graph.neighbors("A") == ["B"] and graph.neighbors("B") == ["A"] and graph.weight("B", "A") == 4
graph.add_edge("A", "B", 9)
assert graph.weight("A", "B") == 9 and graph.neighbors("A") == ["B"] and graph.weight("B", "A") == 9
directed = Graph(True)
directed.add_edge("A", "B")
assert directed.neighbors("B") == [] and directed.has_vertex("B") and directed.weight("A", "B") == 1
try:
    graph.add_edge("A", "A")
    raise AssertionError("a self-loop must raise")
except ValueError:
    pass


# ---- 23 Fix the doubled edge count -----------------------------------------------------------------------
# Approach: (the code is Graph.edge_count above.) The buggy version returned the number of stored entries. That is right
# when directed (one entry per arrow) but doubles an undirected graph (one entry at each end). Halve it for undirected.
triangle = Graph()
for a, b in ((0, 1), (1, 2), (0, 2)):
    triangle.add_edge(a, b)
assert triangle.edge_count() == 3
arrows_graph = Graph(True)
for a, b in ((0, 1), (1, 0), (1, 2)):
    arrows_graph.add_edge(a, b)
assert arrows_graph.edge_count() == 3 and Graph().edge_count() == 0


# ---- 24 Could it be connected? ---------------------------------------------------------------------------
# Approach: two quick facts rule connectivity OUT: a vertex with no neighbour can never be reached, and V vertices need at
# least V - 1 edges. A True only means "cannot be ruled out". Zero or one vertex counts as connected.
def might_be_connected(adjacency):
    count = len(adjacency)
    if count <= 1:
        return True
    if any(not neighbours for neighbours in adjacency):
        return False
    edge_total = sum(len(neighbours) for neighbours in adjacency) // 2
    return edge_total >= count - 1


assert might_be_connected([[1], [0], [3], [2]]) is False and might_be_connected([[1], [0, 2], [1]]) is True
assert might_be_connected([[1, 2], [0, 2], [0, 1], [4, 5], [3, 5], [3, 4]]) is True  # really two triangles!
assert might_be_connected([]) is True and might_be_connected([[]]) is True and might_be_connected([[1], [0], []]) is False


# ---- 25 Total road length ----------------------------------------------------------------------------
# Approach: add up every stored weight. An undirected edge is stored at BOTH ends, so halve the sum; every arrow of a
# directed graph counts once. (Weights are whole numbers, so the halving is exact.)
def total_road_length(graph):
    total = sum(sum(neighbour_map.values()) for neighbour_map in graph.adjacency.values())
    return total if graph.is_directed else total // 2


roads_graph = Graph()
for a, b, w in (("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("C", "D", 7)):
    roads_graph.add_edge(a, b, w)
assert total_road_length(roads_graph) == 14
one_way = Graph(True)
one_way.add_edge("A", "B", 3)
one_way.add_edge("B", "A", 5)
assert total_road_length(one_way) == 8 and total_road_length(Graph()) == 0


# ---- 26 Remove an edge ---------------------------------------------------------------------------------
# Approach: (the code is Graph.remove_edge above.) No such edge: change nothing and return False. Otherwise delete
# from -> to, and in an undirected graph also the mirror entry to -> from. The vertices stay.
friends = Graph()
friends.add_edge("A", "B")
friends.add_edge("B", "C")
assert friends.remove_edge("B", "A") is True and friends.has_edge("A", "B") is False and friends.has_edge("B", "A") is False
assert friends.remove_edge("A", "B") is False and friends.has_vertex("A") is True and friends.has_edge("B", "C") is True
assert friends.remove_edge("Z", "Y") is False
one_arrow = Graph(True)
one_arrow.add_edge("A", "B")
assert one_arrow.remove_edge("B", "A") is False and one_arrow.has_edge("A", "B") is True
assert one_arrow.remove_edge("A", "B") is True and one_arrow.has_vertex("B") is True


# ---- 27 Remove a vertex -----------------------------------------------------------------------------
# Approach: (the code is Graph.remove_vertex above.) Not in the graph: return False. Otherwise delete its own entry, and
# then remove it from EVERY other vertex's neighbour map: in a directed graph the arrows that point AT it live
# there, and would otherwise point at a vertex that no longer exists.
tri = Graph()
for a, b in (("A", "B"), ("B", "C"), ("A", "C")):
    tri.add_edge(a, b)
assert tri.remove_vertex("A") is True and tri.vertices() == ["B", "C"] and tri.has_edge("B", "A") is False and tri.edge_count() == 1
assert tri.remove_vertex("A") is False and tri.remove_vertex("nobody") is False
into_a = Graph(True)
into_a.add_edge("X", "A")
into_a.add_edge("A", "Y")
assert into_a.remove_vertex("A") is True and into_a.neighbors("X") == [] and into_a.vertices() == ["X", "Y"] and into_a.in_degree("Y") == 0


# ---- 28 Parse a road map ------------------------------------------------------------------------------
# Approach: split on commas, trim every item, skip empty ones. "X-Y" is a road (add_edge creates both places); a lone
# name is a place with no road yet (add_vertex).
def parse_road_map(text, is_directed):
    graph = Graph(is_directed)
    for item in text.split(","):
        item = item.strip()
        if item == "":
            continue
        if "-" in item:
            left, right = (name.strip() for name in item.split("-", 1))
            graph.add_edge(left, right)
        else:
            graph.add_vertex(item)
    return graph


road_map = parse_road_map("A-B, B-C, D", False)
assert road_map.vertices() == ["A", "B", "C", "D"] and road_map.edge_count() == 2 and road_map.degree("D") == 0
assert parse_road_map(" ", False).vertex_count() == 0 and parse_road_map("A - B,", False).has_edge("B", "A")
assert parse_road_map("A-B", True).has_edge("B", "A") is False


# ---- 29 Density of a graph ---------------------------------------------------------------------------
# Approach: edges divided by the most edges possible: V * (V - 1) / 2 undirected, V * (V - 1) directed. Fewer than two
# vertices cannot hold an edge: answer 0 (and never divide by zero).
def graph_density(graph):
    count = graph.vertex_count()
    if count < 2:
        return 0
    most = count * (count - 1) if graph.is_directed else count * (count - 1) / 2
    return graph.edge_count() / most


assert graph_density(tri) == 1  # tri is now the single edge B-C (vertex A was removed in Problem 27)
full = Graph()
for a, b in (("A", "B"), ("B", "C"), ("A", "C")):
    full.add_edge(a, b)
assert graph_density(full) == 1
path_graph = Graph()
path_graph.add_edge("A", "B")
path_graph.add_edge("B", "C")
assert graph_density(path_graph) == 0.6666666666666666
both_ways = Graph(True)
both_ways.add_edge("A", "B")
both_ways.add_edge("B", "A")
single = Graph()
single.add_vertex("A")
assert graph_density(both_ways) == 1 and graph_density(single) == 0 and graph_density(Graph()) == 0


# ---- 30 Sources and sinks ----------------------------------------------------------------------------
# Approach: a SOURCE has in-degree 0 (nothing points at it); a SINK has out-degree 0 (nothing leaves it). Walk the
# vertices in insertion order, so both lists keep that order. A lone vertex is both.
def find_sources_and_sinks(graph):
    sources = [vertex for vertex in graph.vertices() if graph.in_degree(vertex) == 0]
    sinks = [vertex for vertex in graph.vertices() if graph.degree(vertex) == 0]
    return {"sources": sources, "sinks": sinks}


course_graph = Graph(True)
for a, b in (("A", "B"), ("A", "C"), ("B", "C"), ("D", "C")):
    course_graph.add_edge(a, b)
course_graph.add_vertex("E")
assert find_sources_and_sinks(course_graph) == {"sources": ["A", "D", "E"], "sinks": ["C", "E"]}
assert find_sources_and_sinks(Graph(True)) == {"sources": [], "sinks": []}


# ---- 31 Transpose a directed graph ----------------------------------------------------------------------
# Approach: a NEW directed graph with every vertex (even those with no arrows), then for every arrow a -> b with weight
# w add b -> a with the same weight. The original is only read, never changed.
def transpose_graph(graph):
    result = Graph(True)
    for vertex in graph.vertices():
        result.add_vertex(vertex)
    for vertex in graph.vertices():
        for neighbour, weight in graph.adjacency[vertex].items():
            result.add_edge(neighbour, vertex, weight)
    return result


flipped = transpose_graph(course_graph)
assert flipped.is_directed and flipped.neighbors("C") == ["A", "B", "D"] and flipped.neighbors("A") == [] and flipped.has_vertex("E")
assert flipped.neighbors("B") == ["A"] and course_graph.neighbors("A") == ["B", "C"] and flipped.edge_count() == 4
weighted_arrow = Graph(True)
weighted_arrow.add_edge("P", "Q", 7)
assert transpose_graph(weighted_arrow).weight("Q", "P") == 7


# ---- 32 Graph to matrix -----------------------------------------------------------------------------
# Approach: number the vertices 0, 1, 2... in the order of graph.vertices() (labels[i] is the vertex of row and column
# i), then matrix[i][j] is 1 when there is an edge from labels[i] to labels[j]. Weights are ignored.
def graph_to_matrix(graph):
    labels = graph.vertices()
    matrix = [[1 if graph.has_edge(row_label, column_label) else 0 for column_label in labels] for row_label in labels]
    return {"labels": labels, "matrix": matrix}


lone = Graph()
lone.add_edge("A", "B")
lone.add_edge("B", "C")
lone.add_vertex("D")
assert graph_to_matrix(lone) == {
    "labels": ["A", "B", "C", "D"],
    "matrix": [[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
}
assert graph_to_matrix(course_graph)["matrix"][0] == [0, 1, 1, 0, 0] and graph_to_matrix(Graph()) == {"labels": [], "matrix": []}


# ---- 33 Forget the directions -------------------------------------------------------------------------
# Approach: a new UNDIRECTED graph with every vertex. Walk every arrow a -> b: if the undirected edge is already there
# (the opposite arrow was seen first), keep the SMALLER weight; otherwise add it.
def forget_directions(graph):
    result = Graph()
    for vertex in graph.vertices():
        result.add_vertex(vertex)
    for vertex in graph.vertices():
        for neighbour, weight in graph.adjacency[vertex].items():
            if result.has_edge(vertex, neighbour):
                weight = min(weight, result.weight(vertex, neighbour))
            result.add_edge(vertex, neighbour, weight)
    return result


one_way_roads = Graph(True)
one_way_roads.add_edge("A", "B", 3)
one_way_roads.add_edge("B", "A", 5)
one_way_roads.add_edge("B", "C", 2)
one_way_roads.add_vertex("D")
two_way = forget_directions(one_way_roads)
assert not two_way.is_directed and two_way.edge_count() == 2 and two_way.weight("B", "A") == 3 and two_way.has_edge("C", "B") and two_way.has_vertex("D")
assert one_way_roads.weight("B", "A") == 5 and one_way_roads.is_directed
reverse_first = Graph(True)
reverse_first.add_edge("B", "A", 1)
reverse_first.add_edge("A", "B", 8)
assert forget_directions(reverse_first).weight("A", "B") == 1


# ---- 34 Grid to graph ------------------------------------------------------------------------------
# Approach: every open cell '.' is a vertex labelled 'row,column' (add them all first, so a cell with no open neighbour
# still exists). Then join each open cell to the open cell on its RIGHT and the one BELOW it: that reaches every
# touching pair exactly once, and the graph is undirected. Walls are not vertices.
def build_grid_graph(rows):
    graph = Graph()
    for row, line in enumerate(rows):
        for column, cell in enumerate(line):
            if cell == ".":
                graph.add_vertex(str(row) + "," + str(column))
    for row, line in enumerate(rows):
        for column, cell in enumerate(line):
            if cell != ".":
                continue
            for next_row, next_column in ((row, column + 1), (row + 1, column)):
                if next_row < len(rows) and next_column < len(rows[next_row]) and rows[next_row][next_column] == ".":
                    graph.add_edge(str(row) + "," + str(column), str(next_row) + "," + str(next_column))
    return graph


maze = build_grid_graph(["..#", ".#.", "..."])
assert maze.vertex_count() == 7 and maze.edge_count() == 6 and maze.has_edge("0,0", "0,1") and not maze.has_vertex("0,2")
assert not maze.has_edge("1,0", "1,2") and build_grid_graph([]).vertex_count() == 0 and build_grid_graph(["#"]).vertex_count() == 0


# ---- 35 Dead ends in a maze ----------------------------------------------------------------------------
# Approach: build the grid graph (Problem 34) and count the vertices of degree exactly 1. A lone open cell (degree 0)
# is not a dead end.
def count_dead_ends(rows):
    graph = build_grid_graph(rows)
    return sum(1 for vertex in graph.vertices() if graph.degree(vertex) == 1)


assert count_dead_ends(["..#", ".#.", "..."]) == 2 and count_dead_ends(["."]) == 0 and count_dead_ends(["..."]) == 2
assert count_dead_ends([]) == 0 and count_dead_ends(["...", "...", "..."]) == 0


# ---- 36 Build a complete graph ----------------------------------------------------------------------------
# Approach: add the n vertices first (n = 1 has no edges but still one vertex), then join every pair i < j. The result
# has n * (n - 1) / 2 edges and every vertex has degree n - 1.
def build_complete_graph(n):
    graph = Graph()
    for vertex in range(n):
        graph.add_vertex(vertex)
    for first in range(n):
        for second in range(first + 1, n):
            graph.add_edge(first, second)
    return graph


k4 = build_complete_graph(4)
assert k4.vertices() == [0, 1, 2, 3] and k4.edge_count() == 6 and all(k4.degree(v) == 3 for v in range(4))
assert build_complete_graph(1).vertex_count() == 1 and build_complete_graph(1).edge_count() == 0 and build_complete_graph(0).vertex_count() == 0
assert build_complete_graph(30).edge_count() == 435


# ---- 37 Build a star graph ----------------------------------------------------------------------------
# Approach: the hub exists even with no leaves (add_vertex), then join the hub to each leaf. k leaves give k + 1
# vertices and k edges: a tree.
def build_star_graph(hub, leaves):
    graph = Graph()
    graph.add_vertex(hub)
    for leaf in leaves:
        graph.add_edge(hub, leaf)
    return graph


star = build_star_graph("Home", ["A", "B", "C"])
assert star.degree("Home") == 3 and all(star.degree(leaf) == 1 for leaf in "ABC") and star.edge_count() == 3 and star.vertex_count() == 4
solo = build_star_graph("Solo", [])
assert solo.vertex_count() == 1 and solo.edge_count() == 0


# ---- 38 Is it a regular graph? ---------------------------------------------------------------------------
# Approach: collect the set of degrees. One different value means the graph is k-regular: return k (possibly 0).
# Two or more different values: -1.
def regular_degree_of(graph):
    degrees = {graph.degree(vertex) for vertex in graph.vertices()}
    return degrees.pop() if len(degrees) == 1 else -1


ring_triangle = build_complete_graph(3)
assert regular_degree_of(ring_triangle) == 2 and regular_degree_of(path_graph) == -1 and regular_degree_of(single) == 0
assert regular_degree_of(build_complete_graph(5)) == 4


# ---- 39 Check a two-colouring ----------------------------------------------------------------------------
# Approach: CHECKING a colouring needs one look at every edge (finding one would need a walk). Every vertex must have a
# colour that is 0 or 1 (a missing vertex or another value fails), and no edge may join two equal colours.
def is_valid_two_coloring(graph, color_of):
    for vertex in graph.vertices():
        if color_of.get(vertex) not in (0, 1):
            return False
    for vertex in graph.vertices():
        for neighbour in graph.neighbors(vertex):
            if color_of[vertex] == color_of[neighbour]:
                return False
    return True


students = Graph()
for a, b in (("S1", "C1"), ("S1", "C2"), ("S2", "C2")):
    students.add_edge(a, b)
assert is_valid_two_coloring(students, {"S1": 0, "S2": 0, "C1": 1, "C2": 1}) is True
assert is_valid_two_coloring(students, {"S1": 0, "S2": 1, "C1": 1, "C2": 1}) is False
assert is_valid_two_coloring(students, {"S1": 0, "S2": 0, "C1": 1}) is False and is_valid_two_coloring(students, {"S1": 0, "S2": 0, "C1": 1, "C2": 2}) is False


# ---- 40 Clean an edge list --------------------------------------------------------------------------
# Approach: drop every self-loop [a, a]; remember each kept edge as the pair (smaller, larger) in a set so that [a, b] and
# [b, a] are the same edge; keep only the first copy, in the order of first appearance. The input is not changed.
def clean_edge_list(edges):
    seen = set()
    cleaned = []
    for a, b in edges:
        if a == b:
            continue
        pair = (min(a, b), max(a, b))
        if pair not in seen:
            seen.add(pair)
            cleaned.append([pair[0], pair[1]])
    return cleaned


raw = [[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]]
assert clean_edge_list(raw) == [[0, 1], [1, 2]] and raw == [[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]]
assert clean_edge_list([[3, 3]]) == [] and clean_edge_list([]) == []


# ---- 41 Count walks of length two -------------------------------------------------------------------------
# Approach: walks i -> k -> j: A[i][k] * A[k][j] is 1 exactly when both steps exist, so the answer for (i, j) is the sum of
# that product over every middle vertex k. That is the matrix product A * A.
def count_walks_of_length_two(matrix):
    size = len(matrix)
    return [[sum(matrix[i][k] * matrix[k][j] for k in range(size)) for j in range(size)] for i in range(size)]


assert count_walks_of_length_two([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) == [[1, 0, 1], [0, 2, 0], [1, 0, 1]]
assert count_walks_of_length_two([[0, 1, 0], [0, 0, 1], [0, 0, 0]]) == [[0, 0, 1], [0, 0, 0], [0, 0, 0]] and count_walks_of_length_two([]) == []


# ---- 42 Count the triangles ------------------------------------------------------------------------------
# Approach: (A * A)[i][j] counts the common neighbours of i and j. When i and j are also joined, each common neighbour closes a
# triangle. Add (A * A)[i][j] over every cell where A[i][j] = 1: every triangle is counted 6 times (3 edges, each in
# both directions), so divide by 6.
def count_triangles(matrix):
    size = len(matrix)
    squared = count_walks_of_length_two(matrix)
    total = sum(squared[i][j] for i in range(size) for j in range(size) if matrix[i][j] == 1)
    return total // 6


assert count_triangles([[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]) == 1
assert count_triangles(graph_to_matrix(build_complete_graph(4))["matrix"]) == 4 and count_triangles([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) == 0
assert count_triangles([]) == 0 and count_triangles(graph_to_matrix(build_complete_graph(6))["matrix"]) == 20


# ---- 43 Friend suggestions ---------------------------------------------------------------------------
# Approach: the suggestions are the friends of my friends who are not me and not already my friends. Count how many of
# my friends each one shares (the mutual friends), then sort by that count (most first) and by name (alphabetical)
# on ties. Someone who is not in the graph has no friends: [].
def suggest_friends(graph, person):
    my_friends = set(graph.neighbors(person))
    mutual = {}
    for friend in my_friends:
        for candidate in graph.neighbors(friend):
            if candidate != person and candidate not in my_friends:
                mutual[candidate] = mutual.get(candidate, 0) + 1
    return sorted(mutual, key=lambda name: (-mutual[name], name))


social = Graph()
for a, b in (("Ana", "Ben"), ("Ana", "Cy"), ("Ben", "Dee"), ("Cy", "Dee"), ("Cy", "Eve")):
    social.add_edge(a, b)
assert suggest_friends(social, "Ana") == ["Dee", "Eve"] and suggest_friends(social, "Zed") == []
assert suggest_friends(social, "Eve") == ["Ana", "Dee"] and suggest_friends(single, "A") == []


# ---- 44 Binary tree to graph ------------------------------------------------------------------------
# Approach: every parent-child link is an undirected edge. Walk the tree with an explicit stack (no recursion limit
# to worry about) and add one edge per link. The empty tree gives an empty graph; a one-node tree one vertex.
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def tree_to_graph(root):
    graph = Graph()
    if root is None:
        return graph
    graph.add_vertex(root.value)
    stack = [root]
    while stack:
        node = stack.pop()
        for child in (node.left, node.right):
            if child is not None:
                graph.add_edge(node.value, child.value)
                stack.append(child)
    return graph


tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
tree_graph = tree_to_graph(tree)
assert sorted(tree_graph.vertices()) == [1, 2, 3, 4, 5] and tree_graph.edge_count() == 4
assert tree_graph.degree(2) == 3 and tree_graph.degree(4) == 1 and tree_graph.has_edge(1, 3) and not tree_graph.has_edge(4, 5)
assert tree_to_graph(None).vertex_count() == 0 and tree_to_graph(TreeNode(7)).vertices() == [7]


# ---- 45 Array heap as a graph -------------------------------------------------------------------------
# Approach: the node at index i has its parent at (i - 1) // 2. Add every value as a vertex, then one edge from each
# non-root value to its parent's value.
def heap_to_graph(heap):
    graph = Graph()
    for value in heap:
        graph.add_vertex(value)
    for index in range(1, len(heap)):
        graph.add_edge(heap[index], heap[(index - 1) // 2])
    return graph


heap_graph = heap_to_graph([1, 3, 2, 7, 4])
assert heap_graph.edge_count() == 4 and heap_graph.neighbors(3) == [1, 7, 4] and heap_graph.has_edge(1, 2)
assert heap_to_graph([]).vertex_count() == 0 and heap_to_graph([5]).vertices() == [5]


# ---- 46 Count the probes ------------------------------------------------------------------------------
# Approach: build the three shapes from the edge list, then answer "is there an edge from `from` to `to`?" in each,
# counting every stored item you look at and stopping at the first match. Edge list: pairs (O(E)). Adjacency list:
# the neighbours of `from` (O(degree)). Matrix: one cell (O(1)).
def count_probes(vertex_count, edges, from_, to):
    edge_list_probes = len(edges)
    for index, (a, b) in enumerate(edges):
        if (a == from_ and b == to) or (a == to and b == from_):
            edge_list_probes = index + 1
            break
    adjacency = [[] for _ in range(vertex_count)]
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    list_probes = len(adjacency[from_])
    for index, neighbour in enumerate(adjacency[from_]):
        if neighbour == to:
            list_probes = index + 1
            break
    return {"edgeList": edge_list_probes, "adjacencyList": list_probes, "matrix": 1}


probe_edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
assert count_probes(5, probe_edges, 2, 3) == {"edgeList": 4, "adjacencyList": 3, "matrix": 1}
assert count_probes(5, probe_edges, 0, 3) == {"edgeList": 4, "adjacencyList": 2, "matrix": 1}
assert count_probes(5, probe_edges, 0, 1) == {"edgeList": 1, "adjacencyList": 1, "matrix": 1} and count_probes(5, probe_edges, 4, 0) == {"edgeList": 4, "adjacencyList": 0, "matrix": 1}


# ---- 47 Build a circulant graph --------------------------------------------------------------------------
# Approach: put the n vertices on a circle; join each vertex to the k / 2 vertices AFTER it, wrapping around with `% n`
# (that automatically also joins it to the k / 2 before it, because an undirected edge goes both ways). The graph
# is k-regular. k = 2 is the ring; k = 0 leaves n lonely vertices.
def build_circulant_graph(n, k):
    graph = Graph()
    for vertex in range(n):
        graph.add_vertex(vertex)
    for vertex in range(n):
        for step in range(1, k // 2 + 1):
            graph.add_edge(vertex, (vertex + step) % n)
    return graph


ring = build_circulant_graph(6, 2)
assert ring.edge_count() == 6 and all(ring.degree(v) == 2 for v in range(6)) and ring.has_edge(5, 0)
assert build_circulant_graph(5, 4).edge_count() == 10 and regular_degree_of(build_circulant_graph(5, 4)) == 4
assert build_circulant_graph(7, 0).vertex_count() == 7 and build_circulant_graph(7, 0).edge_count() == 0
assert regular_degree_of(build_circulant_graph(12, 6)) == 6 and build_circulant_graph(12, 6).edge_count() == 36


# ---- 48 Can these degrees form a graph? ------------------------------------------------------------------
# Approach: Havel-Hakimi. Sort the degrees descending and take the largest, d. Join that vertex to the next d largest: each
# of them loses 1. If fewer than d vertices are left, or a degree would drop below 0, the answer is False. Repeat
# until the list is empty or all zeros (True). Work on a copy: the input must not change.
def is_graphical_sequence(degrees):
    remaining = sorted(degrees, reverse=True)
    while remaining:
        largest = remaining.pop(0)
        if largest == 0:
            return True  # sorted descending, so everything left is zero too
        if largest > len(remaining):
            return False
        for index in range(largest):
            remaining[index] -= 1
            if remaining[index] < 0:
                return False
        remaining.sort(reverse=True)
    return True


original_degrees = [3, 2, 2, 1]
assert is_graphical_sequence(original_degrees) is True and original_degrees == [3, 2, 2, 1]
assert is_graphical_sequence([3, 3, 1, 1]) is False and is_graphical_sequence([1, 1, 1]) is False and is_graphical_sequence([]) is True
assert is_graphical_sequence([2, 2, 2]) is True and is_graphical_sequence([4, 4, 4, 4, 4]) is True and is_graphical_sequence([0, 0]) is True
assert is_graphical_sequence([5, 1, 1, 1, 1, 1]) is True and is_graphical_sequence([3, 0, 0, 0]) is False


# ---- 49 Bipartite by construction --------------------------------------------------------------------
# Approach: left vertices 'L0'..'L(m-1)' and right vertices 'R0'..'R(n-1)'; add all of them (both groups exist even if the
# other is empty), then join every left vertex to every right one and nothing inside a group. Colouring the left
# group 0 and the right group 1 is always a valid two-colouring (Problem 39).
def build_complete_bipartite(left_count, right_count):
    graph = Graph()
    for index in range(left_count):
        graph.add_vertex("L" + str(index))
    for index in range(right_count):
        graph.add_vertex("R" + str(index))
    for left in range(left_count):
        for right in range(right_count):
            graph.add_edge("L" + str(left), "R" + str(right))
    return graph


k23 = build_complete_bipartite(2, 3)
assert k23.vertex_count() == 5 and k23.edge_count() == 6 and k23.degree("L0") == 3 and k23.degree("R2") == 2 and not k23.has_edge("L0", "L1")
colours = {"L0": 0, "L1": 0, "R0": 1, "R1": 1, "R2": 1}
assert is_valid_two_coloring(k23, colours) is True
only_right = build_complete_bipartite(0, 3)
assert only_right.vertices() == ["R0", "R1", "R2"] and only_right.edge_count() == 0 and build_complete_bipartite(0, 0).vertex_count() == 0


# ---- 50 Design a Graph class -------------------------------------------------------------------------
# Approach: a RUNNING COUNTER edge_total answers edge_count() in O(1). Ask has_edge BEFORE changing anything, so you know
# whether the edge is new: add_edge raises the counter only for a new edge, remove_edge lowers it only when an edge
# was really removed. to_edge_list lists every arrow when directed; when undirected it keeps a set of finished vertices
# and skips a neighbour already in it, so each edge appears once. (In the JavaScript stub this class is also called
# Graph; here it is GraphWithCounter so that it does not replace the kit Graph used by the earlier solutions.)
class GraphWithCounter:
    def __init__(self, is_directed=False):
        self.is_directed = is_directed
        self.adjacency = {}  # vertex -> {neighbour: weight}
        self.edge_total = 0  # must always equal the number of edges

    def add_vertex(self, vertex):
        if vertex not in self.adjacency:
            self.adjacency[vertex] = {}

    def add_edge(self, from_, to, weight=1):
        if from_ == to:
            raise ValueError("self-loops are not allowed: " + str(from_))
        is_new = not self.has_edge(from_, to)
        self.add_vertex(from_)
        self.add_vertex(to)
        self.adjacency[from_][to] = weight
        if not self.is_directed:
            self.adjacency[to][from_] = weight
        if is_new:
            self.edge_total += 1

    def has_edge(self, from_, to):
        return from_ in self.adjacency and to in self.adjacency[from_]

    def remove_edge(self, from_, to):
        if not self.has_edge(from_, to):
            return False
        del self.adjacency[from_][to]
        if not self.is_directed:
            del self.adjacency[to][from_]
        self.edge_total -= 1
        return True

    def neighbors(self, vertex):
        return list(self.adjacency[vertex]) if vertex in self.adjacency else []

    def degree(self, vertex):
        return len(self.adjacency[vertex]) if vertex in self.adjacency else 0

    def edge_count(self):
        return self.edge_total

    def to_edge_list(self):
        edges = []
        finished = set()
        for vertex, neighbour_map in self.adjacency.items():
            for neighbour in neighbour_map:
                if not self.is_directed and neighbour in finished:
                    continue
                edges.append([vertex, neighbour])
            finished.add(vertex)
        return edges

    def density(self):
        count = len(self.adjacency)
        if count < 2:
            return 0
        most = count * (count - 1) if self.is_directed else count * (count - 1) / 2
        return self.edge_total / most


counted = GraphWithCounter()
counted.add_edge("A", "B")
counted.add_edge("B", "C")
counted.add_edge("A", "C")
assert counted.edge_count() == 3
counted.add_edge("B", "A")  # already there: only the weight changes
assert counted.edge_count() == 3
assert counted.remove_edge("A", "B") is True and counted.edge_count() == 2 and counted.remove_edge("A", "B") is False and counted.edge_count() == 2
assert counted.to_edge_list() == [["A", "C"], ["B", "C"]] and counted.density() == 0.6666666666666666
assert counted.has_edge("Z", "A") is False and counted.neighbors("Z") == [] and counted.degree("Z") == 0 and GraphWithCounter().density() == 0
arrows_counted = GraphWithCounter(True)
arrows_counted.add_edge("A", "B")
arrows_counted.add_edge("B", "A")
assert arrows_counted.edge_count() == 2 and arrows_counted.to_edge_list() == [["A", "B"], ["B", "A"]] and arrows_counted.density() == 1
try:
    arrows_counted.add_edge("A", "A")
    raise AssertionError("a self-loop must raise")
except ValueError:
    pass
assert arrows_counted.edge_count() == 2


print("OK")
