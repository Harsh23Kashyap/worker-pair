"""Report the registered finite census without resampling or outcome tuning."""

from pathlib import Path
from fractions import Fraction as F
import json

R = Path(__file__).resolve().parent
assert json.loads((R / "results/independent-validation.json").read_text())["passed"]
raw = json.loads((R / "results/first-results.json").read_text())
report = []
primary = []
secondary = []
for item in raw["graphs"]:
    g = item["graph"]
    rows = item["rows"]
    eligible = [r for r in rows if r["two_worker_endpoint"]]
    regret = [F(r["regret"]) / g["n"] for r in eligible]
    bad = [r["mask"] for r in eligible if F(r["regret"]) > 0]
    counts = {"lower": 0, "tie": 0, "higher": 0}
    for r in eligible:
        difference = F(r["greedy_loss"]) - F(r["fixed_loss"])
        counts[
            "lower" if difference < 0 else "higher" if difference > 0 else "tie"
        ] += 1
    iid = []
    for p in map(F, ["1/10", "3/10", "1/2", "7/10"]):
        values = {
            k: F(0) for k in ["before", "greedy_loss", "oracle_loss", "fixed_loss"]
        }
        mass = F(0)
        for r in rows:
            probability = p ** r["missing"] * (1 - p) ** (
                len(g["edges"]) - r["missing"]
            )
            mass += probability
            for k in values:
                values[k] += probability * F(r[k]) / g["n"]
        assert mass == 1
        iid.append(
            {
                "failure_probability": str(p),
                "expectations_normalized": {k: str(v) for k, v in values.items()},
                "scope": "Unconditional over all masks; restore min(2,missing) workers.",
            }
        )
    result = {
        "graph": g["id"],
        "primary": g["primary"],
        "masks": len(rows),
        "two_worker_masks": len(eligible),
        "greedy_regret_positive": len(bad),
        "greedy_oracle_ties": len(eligible) - len(bad),
        "mean_normalized_regret": str(sum(regret) / len(regret)),
        "max_normalized_regret": str(max(regret)),
        "all_positive_regret_masks": bad,
        "greedy_vs_fixed": counts,
        "iid": iid,
    }
    report.append(result)
    (primary if g["primary"] else secondary).extend(regret)
summary = {
    "complete": True,
    "all_masks": sum(r["masks"] for r in report),
    "primary": {
        "cases": len(primary),
        "positive_regret": sum(v > 0 for v in primary),
        "mean_normalized_regret": str(sum(primary) / len(primary)),
        "max_normalized_regret": str(max(primary)),
    },
    "secondary": {
        "cases": len(secondary),
        "positive_regret": sum(v > 0 for v in secondary),
        "mean_normalized_regret": str(sum(secondary) / len(secondary)),
    },
    "graphs": report,
    "limits": [
        "Authored fixed graph census, not observed cluster failures.",
        "Exact finite effects, no sampling confidence interval or generalization proof.",
        "Worker budget matched; pair search uses more planning compute.",
        "Coefficient error proxy is not actual optimization error or convergence.",
        "Not original MPI/LPS/dataset experiment reproduction.",
    ],
}
(R / "results/first-analysis.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({k: v for k, v in summary.items() if k != "graphs"}, indent=2))
