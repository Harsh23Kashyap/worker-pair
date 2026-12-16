"""Enumerate all masks once; preserve the first complete scientific output."""

from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json, hashlib
from components import decode

R = Path(__file__).resolve().parent
for name, sha in json.loads((R / "FREEZE.json").read_text())["files"].items():
    assert hashlib.sha256((R / name).read_bytes()).hexdigest() == sha, name
out = R / "results/first-results.json"
assert not out.exists(), "First output already exists; no overwrite"
out.parent.mkdir(exist_ok=True)
all_graphs = []
for graph in json.loads((R / "cohort.json").read_text())["graphs"]:
    n, edges = graph["n"], graph["edges"]
    m = len(edges)
    losses = [decode(n, edges, mask)[0] for mask in range(1 << m)]
    rows = []
    for mask, before in enumerate(losses):
        missing = [j for j in range(m) if not mask & (1 << j)]
        budget = min(2, len(missing))
        chosen = []
        cur = mask
        for _ in range(budget):
            j = min(
                (j for j in missing if j not in chosen),
                key=lambda j: (losses[cur | (1 << j)], j),
            )
            chosen.append(j)
            cur |= 1 << j
        pairs = list(combinations(missing, budget))
        best = min(
            pairs, key=lambda pair: (losses[mask | sum(1 << j for j in pair)], pair)
        )
        oracle_mask = mask | sum(1 << j for j in best)
        fixed = tuple(missing[:budget])
        fixed_mask = mask | sum(1 << j for j in fixed)
        assert losses[oracle_mask] <= losses[cur] <= before
        rows.append(
            {
                "mask": mask,
                "missing": len(missing),
                "two_worker_endpoint": len(missing) >= 2,
                "before": str(before),
                "greedy": chosen,
                "greedy_steps": [
                    str(losses[mask | sum(1 << j for j in chosen[:k])])
                    for k in range(budget + 1)
                ],
                "greedy_loss": str(losses[cur]),
                "oracle": list(best),
                "oracle_loss": str(losses[oracle_mask]),
                "fixed": list(fixed),
                "fixed_loss": str(losses[fixed_mask]),
                "regret": str(losses[cur] - losses[oracle_mask]),
            }
        )
    all_graphs.append({"graph": graph, "rows": rows})
    print(graph["id"], len(rows), "complete", flush=True)
out.write_text(
    json.dumps({"complete": True, "graphs": all_graphs}, separators=(",", ":")) + "\n"
)
print("First9216maskcensus saved; no aggregate outcomes inspected", flush=True)
