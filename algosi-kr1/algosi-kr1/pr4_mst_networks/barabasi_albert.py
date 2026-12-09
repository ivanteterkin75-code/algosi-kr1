"""ПР4, мини-проект 1: модель Барабаши — Альберт (предпочтительное присоединение)."""
import random

random.seed(42)
m0, m, N = 3, 2, 1000

adj = {i: set() for i in range(m0)}
for i in range(m0):
    for j in range(i + 1, m0):
        adj[i].add(j)
        adj[j].add(i)

for new in range(m0, m0 + N):
    chosen = set()
    while len(chosen) < m:
        nodes = list(adj.keys())
        weights = [len(adj[v]) for v in nodes]
        v = random.choices(nodes, weights=weights, k=1)[0]
        if v not in chosen:
            chosen.add(v)
    adj[new] = set()
    for v in chosen:
        adj[new].add(v)
        adj[v].add(new)

leaders = sorted(((len(neigh), v) for v, neigh in adj.items()), reverse=True)[:5]
print("Топ-5 хабов (степень, узел):", leaders)
