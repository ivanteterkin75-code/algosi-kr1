"""ПР5, задание 2: компоненты связности и двудольность."""
from collections import deque

graph = {
    'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B', 'D'], 'D': ['C'],
    'E': ['F'], 'F': ['E', 'G'], 'G': ['F'],
    'H': [],
    'I': ['J', 'L'], 'J': ['I', 'K'], 'K': ['J', 'L'], 'L': ['I', 'K'],
}


def find_components(graph):
    visited, components = set(), []
    for s in graph:
        if s not in visited:
            comp, stack = set(), [s]
            while stack:
                v = stack.pop()
                if v not in visited:
                    visited.add(v)
                    comp.add(v)
                    stack.extend(n for n in graph[v] if n not in visited)
            components.append(comp)
    return components


def is_bipartite(graph, comp):
    start = sorted(comp)[0]
    color = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for nb in graph[v]:
            if nb not in color:
                color[nb] = 1 - color[v]
                queue.append(nb)
            elif color[nb] == color[v]:
                return False, (v, nb)
    return True, color


if __name__ == "__main__":
    for i, comp in enumerate(find_components(graph), 1):
        print(f"Компонента {i}:", sorted(comp))
        ok, res = is_bipartite(graph, comp)
        if ok:
            print("  двудольная, раскраска:", dict(sorted(res.items())))
        else:
            print(f"  НЕ двудольная: смежные {res[0]} и {res[1]} получили один цвет")
