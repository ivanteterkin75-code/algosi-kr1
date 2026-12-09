"""ПР4: остовное дерево (Краскал, Прим), раскраска Вельша — Пауэлла."""
import heapq

EDGES = [("D", "F", 1), ("B", "D", 2), ("D", "E", 2), ("A", "D", 3), ("A", "B", 4),
         ("B", "C", 5), ("C", "D", 5), ("B", "E", 6), ("A", "C", 7), ("E", "F", 9)]


def kruskal(edges):
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    mst = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            mst.append((u, v, w))
    return mst


def prim(edges, start):
    adj = {}
    for u, v, w in edges:
        adj.setdefault(u, []).append((w, u, v))
        adj.setdefault(v, []).append((w, v, u))
    seen, mst, pq = {start}, [], list(adj[start])
    heapq.heapify(pq)
    while pq and len(seen) < len(adj):
        w, u, v = heapq.heappop(pq)
        if v in seen:
            continue
        seen.add(v)
        mst.append((u, v, w))
        for e in adj[v]:
            if e[2] not in seen:
                heapq.heappush(pq, e)
    return mst


def welsh_powell(adj):
    order = sorted(adj, key=lambda v: -len(adj[v]))
    color, c = {}, 0
    while len(color) < len(adj):
        c += 1
        for v in order:
            if v not in color and all(color.get(n) != c for n in adj[v]):
                color[v] = c
    return color


def exact_coloring(adj, k):
    """Перебор с возвратом: раскраска в k цветов или None."""
    vs = sorted(adj, key=lambda v: -len(adj[v]))
    color = {}

    def go(i):
        if i == len(vs):
            return True
        for c in range(1, k + 1):
            if all(color.get(n) != c for n in adj[vs[i]]):
                color[vs[i]] = c
                if go(i + 1):
                    return True
                del color[vs[i]]
        return False

    return dict(color) if go(0) else None


if __name__ == "__main__":
    k, p = kruskal(EDGES), prim(EDGES, "A")
    print("Краскал:", k, "вес", sum(w for *_, w in k))
    print("Прим:   ", p, "вес", sum(w for *_, w in p))

    # Задание 3 / мини-проект 2 (граф несовместимости переменных)
    reg = [("x1", "x2"), ("x1", "x3"), ("x1", "x4"), ("x2", "x3"), ("x2", "x5"),
           ("x3", "x6"), ("x4", "x5"), ("x4", "x6"), ("x5", "x6")]
    adj = {}
    for u, v in reg:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    col = welsh_powell(adj)
    print("Вельш — Пауэлл (жадная, не всегда оптимально):", dict(sorted(col.items())),
          "цветов:", len(set(col.values())))
    for k in (2, 3):
        res = exact_coloring(adj, k)
        print(f"Точный перебор, {k} цвета:", dict(sorted(res.items())) if res else "невозможно")
    bad = [e for e in reg if e in [("x3", "x6")]]
    print("Проверка раскраски из docx {x1,x5},{x2,x4},{x3,x6}: ребро x3–x6 есть ->", bool(bad), "(раскраска неверна)")
