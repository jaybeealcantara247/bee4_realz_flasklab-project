from collections import defaultdict


class Vertex:
    def __init__(self, key):
        self.id = key
        self.connectedTo = {}

    def addNeighbor(self, nbr, weight=0):
        self.connectedTo[nbr] = weight

    def __str__(self):
        return f"{self.id} connectedTo: {[x.id for x in self.connectedTo]}"

    def getConnections(self):
        return self.connectedTo.keys()

    def getId(self):
        return self.id

    def getWeight(self, nbr):
        return self.connectedTo[nbr]


class Graph:
    def __init__(self):
        self.vertList = {}
        self.numVertices = 0

    def addVertex(self, key):
        if key not in self.vertList:
            self.numVertices += 1
            newVertex = Vertex(key)
            self.vertList[key] = newVertex
            return newVertex
        return self.vertList[key]

    def getVertex(self, n):
        return self.vertList.get(n, None)

    def __contains__(self, n):
        return n in self.vertList

    def addEdge(self, f, t, weight=0):
        if f not in self.vertList:
            self.addVertex(f)
        if t not in self.vertList:
            self.addVertex(t)
        self.vertList[f].addNeighbor(self.vertList[t], weight)

    def getVertices(self):
        return self.vertList.keys()

    def __iter__(self):
        return iter(self.vertList.values())

    def get_edge_list(self):
        edges = []
        for v in self:
            for w in v.getConnections():
                edges.append((v.getId(), w.getId(), v.getWeight(w)))
        return edges

    def get_adjacency_list(self):
        adj = {}
        for v in self:
            adj[v.getId()] = {w.getId(): v.getWeight(w) for w in v.getConnections()}
        return adj

    def get_adjacency_matrix(self):
        keys = sorted(list(self.vertList.keys()), key=lambda x: str(x))
        matrix = []
        for r in keys:
            row = []
            v_r = self.vertList[r]
            for c in keys:
                v_c = self.vertList[c]
                if v_c in v_r.connectedTo:
                    row.append(v_r.getWeight(v_c))
                else:
                    row.append("")
            matrix.append((r, row))
        return keys, matrix


def build_default_weighted_graph():
    g = Graph()
    for i in range(6):
        g.addVertex(i)
    edges = [
        (0, 1, 5), (0, 5, 2), (1, 2, 4),
        (2, 3, 9), (3, 4, 7), (3, 5, 3),
        (4, 0, 1), (5, 4, 8), (5, 2, 1)
    ]
    for f, t, w in edges:
        g.addEdge(f, t, w)
    return g


def generate_edges(graph):
    edges = []
    for node in graph:
        for neighbour in graph[node]:
            edges.append((node, neighbour))
    return edges


def build_default_dict_graph():
    graph = defaultdict(list)
    pairs = [
        ('a', 'c'), ('b', 'c'), ('b', 'e'),
        ('c', 'd'), ('c', 'e'), ('c', 'a'),
        ('c', 'b'), ('e', 'b'), ('d', 'c'), ('e', 'c')
    ]
    for u, v in pairs:
        graph[u].append(v)
    graph['f'] = []
    return dict(graph)