"""ПР5, задание 3: топологическая сортировка и кратчайший путь (BFS)."""
from collections import deque

graph = {
    'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['E', 'F'],
    'D': ['G'], 'E': ['G', 'H'], 'F': ['G'],
    'G': ['H'], 'H': [],
}


def topological_sort(graph):
    visited, result = set(), []

    def dfs(v):
        visited.add(v)
        for nb in graph[v]:
            if nb not in visited:
                dfs(nb)
        result.append(v)

    for v in graph:
        if v not in visited:
            dfs(v)
    return result[::-1]


def shortest_path(graph, s, t):
    prev = {s: None}
    queue = deque([s])
    while queue:
        v = queue.popleft()
        if v == t:
            break
        for nb in graph[v]:
            if nb not in prev:
                prev[nb] = v
                queue.append(nb)
    path, v = [], t
    while v is not None:
        path.append(v)
        v = prev[v]
    return path[::-1]


if __name__ == "__main__":
    print("Топологический порядок:", topological_sort(graph))
    p = shortest_path(graph, 'A', 'H')
    print("Кратчайший путь:", ' -> '.join(p), "| длина:", len(p) - 1)
