"""ПР3: максимальный поток (Эдмондс — Карп) и минимальный разрез."""
from collections import deque, defaultdict


def edmonds_karp(arcs, s, t):
    cap = defaultdict(lambda: defaultdict(int))
    for u, v, c in arcs:
        cap[u][v] += c
        cap[v][u] += 0
    flow, steps = 0, []
    while True:
        prev = {s: None}
        q = deque([s])
        while q and t not in prev:           # BFS: кратчайший по числу рёбер путь
            u = q.popleft()
            for v, c in cap[u].items():
                if c > 0 and v not in prev:
                    prev[v] = u
                    q.append(v)
        if t not in prev:
            break
        path, v = [], t
        while v is not None:
            path.append(v)
            v = prev[v]
        path.reverse()
        push = min(cap[u][v] for u, v in zip(path, path[1:]))
        for u, v in zip(path, path[1:]):
            cap[u][v] -= push
            cap[v][u] += push
        flow += push
        steps.append((path, push))
    reach, q = {s}, deque([s])               # S' = достижимые в остаточной сети
    while q:
        u = q.popleft()
        for v, c in cap[u].items():
            if c > 0 and v not in reach:
                reach.add(v)
                q.append(v)
    cut = [(u, v, c) for u, v, c in arcs if u in reach and v not in reach]
    return flow, steps, reach, cut


def run(title, arcs, s, t):
    flow, steps, reach, cut = edmonds_karp(arcs, s, t)
    print(f"\n{title}\n  максимальный поток = {flow}")
    for p, f in steps:
        print("  путь", " -> ".join(map(str, p)), f"(+{f})")
    print("  S' =", sorted(reach, key=str), "| разрез:", cut, "| ёмкость", sum(c for *_, c in cut))


if __name__ == "__main__":
    run("Задание 1 (1 -> 6)",
        [(1, 2, 3), (1, 4, 5), (4, 2, 4), (2, 3, 5), (3, 6, 5), (3, 5, 6), (4, 5, 2), (5, 6, 7)], 1, 6)
    run("Задание 2 (S -> T)",
        [("S", "A", 10), ("S", "B", 5), ("A", "C", 8), ("C", "E", 6), ("C", "D", 3), ("B", "D", 6),
         ("D", "E", 5), ("D", "F", 5), ("E", "F", 8), ("F", "T", 10)], "S", "T")
    run("Задание 3 (S -> T)",
        [("S", "A", 12), ("S", "B", 7), ("A", "C", 5), ("B", "C", 3), ("C", "E", 6), ("C", "D", 10),
         ("D", "E", 5), ("E", "F", 5), ("D", "F", 4), ("F", "T", 7)], "S", "T")
    run("Повышенная 1 (1 -> 9)",
        [(1, 2, 28), (2, 3, 23), (2, 7, 5), (3, 5, 23), (3, 4, 19), (4, 5, 46), (4, 6, 12), (6, 9, 17),
         (5, 9, 21), (3, 7, 47), (7, 8, 11), (8, 9, 43), (5, 1, 41)], 1, 9)
    run("Повышенная 4 (Эдмондс — Карп)",
        [("S", "A", 10), ("S", "B", 5), ("A", "C", 9), ("B", "C", 4), ("B", "D", 8), ("C", "T", 10),
         ("D", "T", 10)], "S", "T")
