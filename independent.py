"""Rational normal equations; does not use the component/parity formula."""

from fractions import Fraction as F


def project(n, edges, mask):
    active = [edge for j, edge in enumerate(edges) if mask & (1 << j)]
    k = len(active)
    if not k:
        return F(n), [F(0)] * n, []
    system = [[F(len(set(e) & set(f))) for f in active] + [F(2)] for e in active]
    row = 0
    pivots = []
    for col in range(k):
        pivot = next((i for i in range(row, k) if system[i][col]), None)
        if pivot is None:
            continue
        system[row], system[pivot] = system[pivot], system[row]
        scale = system[row][col]
        system[row] = [v / scale for v in system[row]]
        for i in range(k):
            if i != row and system[i][col]:
                scale = system[i][col]
                system[i] = [a - scale * b for a, b in zip(system[i], system[row])]
        pivots.append(col)
        row += 1
    assert all(any(r[:-1]) or not r[-1] for r in system)
    w = [F(0)] * k
    for i, col in enumerate(pivots):
        w[col] = system[i][-1]
    alpha = [F(0)] * n
    for (u, v), value in zip(active, w):
        alpha[u] += value
        alpha[v] += value
    assert all(alpha[u] + alpha[v] == 2 for u, v in active)
    return sum((v - 1) ** 2 for v in alpha), alpha, w
