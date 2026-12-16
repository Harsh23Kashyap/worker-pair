"""Exact Section III coefficient projection from connected-component parity."""

from fractions import Fraction
from collections import deque


def decode(n, edges, mask):
    adjacency = [[] for _ in range(n)]
    for j, (u, v) in enumerate(edges):
        if mask & (1 << j):
            adjacency[u].append(v)
            adjacency[v].append(u)
    color = {}
    components = []
    alpha = [Fraction(0) for _ in range(n)]
    loss = Fraction(0)
    for start in range(n):
        if start in color:
            continue
        color[start] = 0
        queue = deque([start])
        sides = [[], []]
        bipartite = True
        while queue:
            u = queue.popleft()
            sides[color[u]].append(u)
            for v in adjacency[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    bipartite = False
        a, b = map(len, sides)
        contribution = Fraction((a - b) ** 2, a + b) if bipartite else Fraction(0)
        loss += contribution
        for side in (0, 1):
            value = (
                Fraction(2 * len(sides[1 - side]), a + b) if bipartite else Fraction(1)
            )
            for v in sides[side]:
                alpha[v] = value
        components.append(
            dict(
                vertices=sorted(sides[0] + sides[1]),
                sides=[sorted(s) for s in sides],
                bipartite=bipartite,
                loss=str(contribution),
            )
        )
    assert sum((a - 1) ** 2 for a in alpha) == loss
    return loss, alpha, components
