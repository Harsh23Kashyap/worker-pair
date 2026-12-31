# Worker Pair

[Open the recovery desk](https://harsh23kashyap.github.io/worker-pair/)

A finite worker-restoration study related to Margalit Glasgow and Mary Wootters’s [Approximate Gradient Coding with Optimal Decoding](https://arxiv.org/abs/2006.09638v4).

## Finding

Choosing the best immediate repair twice misses the best joint pair in **87 of 8,166 primary failure patterns**. All other primary cases tie. One Möbius-ladder case starts with squared coefficient error 4: greedy restoration ends at 4/3, while a different pair reaches 0. Both restore exactly two workers; joint search uses more planning computation.

The complete frozen census has 9,216 survivor masks on four authored small cubic graphs. The cube and Möbius ladder are primary; triangular prism and K3,3 are secondary. There is no random graph search, post-outcome tuning or sampling confidence interval. Every mask and all positive-regret witnesses remain available.

## What is reproduced and extended

The source’s unsigned vertex-edge assignment and SectionIII parity characterization give the optimal coefficient projection. This project implements that characterization, checks it independently, and extends it to a concrete two-worker recovery what-if desk. This is not an improved decoder or a new asymptotic coding result.

Change the graph or surviving-worker mask, toggle individual workers, compare greedy/joint/fixed plans and inspect the three recovery stages. Component explanations show the source of residual error. Notes stay local; text,JSON and escapedHTML reviews are exportable. The application verifies catalogue and graph hashes before displaying controls.

## Verify locally

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python check_fixtures.py
python validate.py
python scripts/build_site.py
python -m http.server 8000 --directory _site
```

The independent checker uses rational normal equations and NumPy least squares for all9,216 original projections, and checks every policy choice. The build verifies19protected scientific files and explicitly publishes15runtime assets. Maintenance does not rerun or replace first scientific outputs.

Read [findings](FINDINGS.md), [prospective protocol](PROTOCOL.md), [source pin](SOURCE_PIN.json) and [complete reading coverage](SOURCE_READING.md). The prospective private freeze was d5907ba; the public repository is a curated release rather than its private execution history. Private PDFs, contact pages, environments and QA are excluded.

## Limits

Authored finite topology census; no real failure traces, cluster deployment, recovery latency, stale-gradient study or training trajectories. This is the paper’s coefficient-error proxy, not actual optimization error. No MPI/Sherlock/LPS experiment reproduction or theorem-level performance claim. Graphs are small and not asserted to meet the paper’s asymptotic-expander conditions. First-result files and exact rational ties are preserved.

Paper and coauthor attribution remain; local fonts include licenses and provenance. Independent work by Harsh Kashyap; no affiliation implied.
