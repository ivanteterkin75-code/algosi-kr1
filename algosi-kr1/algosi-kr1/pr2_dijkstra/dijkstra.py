"""ПР2: алгоритм Дейкстры (с восстановлением пути)."""
import heapq


def dijkstra(graph, s):
    dist = {v: float("inf") for v in graph}
    prev = {v: None for v in graph}
    dist[s] = 0
    pq = [(0, s)]
    done = set()
    while pq:
        d, v = heapq.heappop(pq)
        if v in done:
            continue
        done.add(v)
        for w, c in graph[v]:
            if d + c < dist[w]:
                dist[w] = d + c
                prev[w] = v
                heapq.heappush(pq, (dist[w], w))
    return dist, prev


def path(prev, t):
    p = []
    while t is not None:
        p.append(t)
        t = prev[t]
    return p[::-1]


def build(edges, directed):
    g = {}
    for u, v, c in edges:
        g.setdefault(u, []).append((v, c))
        g.setdefault(v, [])
        if not directed:
            g[v].append((u, c))
    return g


def show(title, edges, directed, s, t):
    dist, prev = dijkstra(build(edges, directed), s)
    print(f"{title}: {' -> '.join(map(str, path(prev, t)))}, длина {dist[t]}")


if __name__ == "__main__":
    show("Задание 1 (орграф 1->6)",
         [(1, 2, 1), (1, 4, 7), (2, 3, 4), (3, 1, 2), (3, 4, 13), (4, 5, 1), (5, 3, 12), (5, 6, 5), (6, 3, 2)],
         True, 1, 6)
    show("Задание 2 (граф 1->6)",
         [(1, 2, 3), (1, 4, 7), (1, 5, 8), (2, 3, 1), (2, 4, 4), (3, 4, 2), (3, 6, 3), (4, 5, 3), (4, 6, 4), (5, 6, 9)],
         False, 1, 6)
    show("Задание 3 (склад S -> ТЦ T)",
         [("S", "A", 5), ("S", "B", 10), ("A", "C", 3), ("A", "T", 12), ("B", "C", 2), ("C", "T", 4)],
         False, "S", "T")
    g = build([("S", "A", 10), ("S", "B", 15), ("A", "C", 12), ("A", "D", 15), ("B", "E", 10),
               ("C", "F", 5), ("D", "F", 10), ("D", "G", 20), ("E", "G", 5), ("F", "G", 10)], False)
    dist, _ = dijkstra(g, "S")
    print("Повышенная 1 (от S до всех):", dist)
    show("Повышенная 2 (граф 1->8)",
         [(1, 2, 4), (1, 3, 3), (1, 4, 7), (2, 4, 6), (2, 5, 4), (3, 6, 3), (3, 7, 4), (4, 7, 11),
          (5, 6, 7), (5, 8, 4), (6, 8, 8), (7, 8, 5)], False, 1, 8)
