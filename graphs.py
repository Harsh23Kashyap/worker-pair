"""Four fixed connected cubic assignments; workers are sorted undirected edges."""


def assignments():
    cube = [(u, u ^ (1 << bit)) for u in range(8) for bit in range(3)]
    ladder = [(u, (u + 1) % 8) for u in range(8)] + [(u, u + 4) for u in range(4)]
    prism = (
        [(u, (u + 1) % 3) for u in range(3)]
        + [(u + 3, (u + 1) % 3 + 3) for u in range(3)]
        + [(u, u + 3) for u in range(3)]
    )
    bipartite = [(u, v) for u in range(3) for v in range(3, 6)]
    rows = []
    for name, n, edges, primary in [
        ("cube", 8, cube, True),
        ("mobius", 8, ladder, True),
        ("prism", 6, prism, False),
        ("k33", 6, bipartite, False),
    ]:
        edges = sorted({tuple(sorted(edge)) for edge in edges})
        assert len(edges) == n * 3 // 2
        assert all(sum(v in e for e in edges) == 3 for v in range(n))
        rows.append(dict(id=name, n=n, edges=edges, primary=primary))
    return rows
