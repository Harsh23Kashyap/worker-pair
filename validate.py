"""Independently reconstruct every source loss and repair-policy choice."""

from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json
import numpy as np
from independent import project

R = Path(__file__).resolve().parent
raw = json.loads((R / "results/first-results.json").read_text())
assert raw["complete"]
count = 0
for item in raw["graphs"]:
    graph = item["graph"]
    n = graph["n"]
    edges = graph["edges"]
    m = len(edges)
    assert len(item["rows"]) == 1 << m
    losses = []
    for mask in range(1 << m):
        loss, alpha, _ = project(n, edges, mask)
        active = [e for j, e in enumerate(edges) if mask & (1 << j)]
        a = np.zeros((n, len(active)))
        for j, (u, v) in enumerate(active):
            a[u, j] = 1
            a[v, j] = 1
        w = np.linalg.lstsq(a, np.ones(n), rcond=None)[0]
        num = a @ w
        assert np.max(np.abs(num - np.array(list(map(float, alpha))))) < 1e-10
        assert abs(float(loss) - float(np.sum((num - 1) ** 2))) < 1e-10
        assert str(loss) == item["rows"][mask]["before"]
        losses.append(loss)
        count += 1
    for row in item["rows"]:
        mask = row["mask"]
        missing = [j for j in range(m) if not (mask >> j) & 1]
        k = min(2, len(missing))
        current = mask
        choice = []
        steps = [str(losses[mask])]
        for _ in range(k):
            best = min(
                (j for j in missing if j not in choice),
                key=lambda j: (losses[current | (1 << j)], j),
            )
            choice.append(best)
            current |= 1 << best
            steps.append(str(losses[current]))
        pairs = list(combinations(missing, k))
        oracle = min(pairs, key=lambda p: (losses[mask | sum(1 << j for j in p)], p))
        fixed = missing[:k]
        assert row["greedy"] == choice and row["greedy_steps"] == steps
        assert row["oracle"] == list(oracle) and row["fixed"] == fixed
        assert F(row["greedy_loss"]) == losses[current]
        assert F(row["oracle_loss"]) == losses[mask | sum(1 << j for j in oracle)]
        assert F(row["fixed_loss"]) == losses[mask | sum(1 << j for j in fixed)]
        assert F(row["regret"]) == F(row["greedy_loss"]) - F(row["oracle_loss"])
        assert row["two_worker_endpoint"] == (len(missing) >= 2) and row[
            "missing"
        ] == len(missing)
    print(graph["id"], "independent exact+NumPy+policy checks pass", flush=True)
assert count == 9216
result = {
    "passed": True,
    "masks": count,
    "rational_normal_equation_solves": count,
    "numpy_lstsq_checks": count,
    "all_repair_choices_checked": True,
    "numeric_tolerance": 1e-10,
    "scope": "Finite source projection and every frozen restoration choice; no timing/hardware/convergence claim.",
}
(R / "results/independent-validation.json").write_text(
    json.dumps(result, indent=2) + "\n"
)
print(result)
