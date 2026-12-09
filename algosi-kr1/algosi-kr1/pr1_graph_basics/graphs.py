"""ПР1: представления графов и эйлеровы циклы."""
from collections import defaultdict


def adjacency_matrix(vertices, edges, directed=False):
    idx = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    a = [[0] * n for _ in range(n)]
    for u, v in edges:
        a[idx[u]][idx[v]] = 1
        if not directed:
            a[idx[v]][idx[u]] = 1
    return a


def incidence_matrix(vertices, edges, directed=False):
    idx = {v: i for i, v in enumerate(vertices)}
    b = [[0] * len(edges) for _ in vertices]
    for j, (u, v) in enumerate(edges):
        if directed:
            b[idx[u]][j], b[idx[v]][j] = -1, 1
        else:
            b[idx[u]][j] = b[idx[v]][j] = 1
    return b


def adjacency_lists(vertices, edges, directed=False):
    adj = {v: [] for v in vertices}
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


def degrees(edges):
    d = defaultdict(int)
    for u, v in edges:
        d[u] += 1
        d[v] += 1
    return dict(d)


def is_eulerian(vertices, edges):
    """Эйлеров граф: все степени чётны и рёбра лежат в одной компоненте связности."""
    d = degrees(edges)
    if any(x % 2 for x in d.values()):
        return False
    adj = adjacency_lists(list(d), edges)
    start = next(iter(d))
    seen, stack = set(), [start]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(adj[v])
    return seen == set(d)


def euler_cycle(edges, start):
    """Алгоритм Хирхольцера. Работает и для мультиграфа."""
    adj = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    used, stack, cycle = set(), [start], []
    while stack:
        v = stack[-1]
        while adj[v] and adj[v][-1][1] in used:
            adj[v].pop()
        if adj[v]:
            w, i = adj[v].pop()
            used.add(i)
            stack.append(w)
        else:
            cycle.append(stack.pop())
    return cycle[::-1]


def check_euler_cycle(edges, cycle):
    """Проверка: цикл замкнут и проходит каждое ребро ровно один раз."""
    if cycle[0] != cycle[-1]:
        return False
    need = sorted(tuple(sorted(e)) for e in edges)
    got = sorted(tuple(sorted(p)) for p in zip(cycle, cycle[1:]))
    return need == got


if __name__ == "__main__":
    # Задание 1: орграф
    V = [1, 2, 3, 4, 5]
    E = [(1, 2), (1, 5), (2, 4), (2, 3), (4, 5), (3, 5)]
    print("Матрица смежности:")
    for row in adjacency_matrix(V, E, directed=True):
        print(row)
    print("Матрица инцидентности (-1 исходит, +1 входит):")
    for row in incidence_matrix(V, E, directed=True):
        print(row)
    print("Списки смежности:", adjacency_lists(V, E, directed=True))

    # Задание 3: эйлеровость
    V3 = list(range(1, 7))
    E3 = [(1, 2), (1, 6), (2, 3), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6), (4, 5), (5, 6)]
    print("\nСтепени:", dict(sorted(degrees(E3).items())))
    print("Эйлеров:", is_eulerian(V3, E3))
    mine = euler_cycle(E3, 2)
    print("Цикл (Хирхольцер):", mine, check_euler_cycle(E3, mine))
    doc = [2, 3, 4, 5, 6, 1, 2, 6, 3, 5, 2]
    print("Цикл из отчёта корректен:", check_euler_cycle(E3, doc))

    # Повышенная сложность 3: достроение до эйлерова
    EH = [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "E"), ("C", "D"), ("C", "F"),
          ("D", "G"), ("E", "F"), ("E", "H"), ("F", "G"), ("F", "H"), ("G", "H")]
    odd = sorted(v for v, x in degrees(EH).items() if x % 2)
    print("\nНечётные вершины:", odd)
    EH2 = EH + [("A", "E"), ("B", "G"), ("D", "H")]
    print("После добавления (A,E),(B,G),(D,H) эйлеров:", is_eulerian(None, EH2))
    cyc = list("AEHGFHDGBEFCDACBA")
    print("Цикл из отчёта корректен:", check_euler_cycle(EH2, cyc))
