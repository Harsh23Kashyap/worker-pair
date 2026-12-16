# Two-worker recovery: finite results

The first frozen study found that choosing the best immediate repair twice is not always the best two-worker plan. Across all8,166 eligible failure masks on the two primary eight-block graphs, greedy has positive exact regret in87cases (about1.065%). The other8,079 tie the exhaustive pair’s loss. Mean normalized regret is251/244980(about0.001025); maximum1/6. This is a finite authored census, not an estimate for production failures.

## By fixed graph

| Graph | Eligible masks | Greedy misses joint optimum | Mean normalized regret | Maximum |
|---|---:|---:|---:|---:|
| Cube |4083|8|19/61245|1/6|
| Möbius ladder |4083|79|71/40830|1/6|
| Triangular prism (secondary) |502|7|1/502|2/9|
| K3,3 (secondary) |502|0|0|0|

Greedy versus fixed-first-worker ordering is lower in1338cube/1638Möbius/122prism/95K3,3masks; the remaining masks tie, and none have higher loss in this census. These comparisons are less demanding than exhaustive pair selection. The strongest comparator is the joint pair search at the same two-worker recovery budget, with more planning computation. No claim of a faster planner.

## A retained counterexample

Möbius mask20 has active workers2and4 (zero-based sorted-edge IDs). Initial squared coefficient residualD=4. Greedy restores workers5then1, with D=2then4/3. Joint search restores workers6and7 and reachesD=0; fixed workers0and1 giveD=16/5. Normalizing by8blocks gives greedy regret1/6. This was selected descriptively from the registered complete results, not used to tune graphs or methods. The full positive-regret lists and all ties remain in first-analysis.json; all9,216 masks are saved.

## Source reproduction and independent checks

Own implementation of Glasgow/Wootters DefinitionII.2,Equation3 and SectionIII: worker=unsigned graph edge, data block=vertex. For each surviving graph, bipartite componentC with side sizesa,b contributes(a−b)²/(a+b); an odd-cycle component contributes0. This characterization belongs to the paper. Seven hand fixtures and all their submasks agree with a separate rational normal-equation solver. All9,216 study projections, NumPy least-squares checks, every greedy step, exhaustive pair, fixed choice and regret independently pass; floating comparison tolerance1e-10, policy ties exact rational.

The prospective freeze is d5907ba. PROTOCOL.md,code,graphs,cohort,analyzer and validator were committed before first outcomes. First outputs and first successful validation retained, no scientific reruns or tuning. Four exact IID failure averages are secondary, unconditional and use p^missing(1−p)^active with repairmin(2,missing); these are model calculations, not measured failure rates. No sampling intervals are appropriate to this complete fixed census.

## What this adds and does not establish

It turns the paper’s static decoder characterization into a concrete worker-recovery what-if tool and tests greedy against a joint budget. It does not improve the source’s optimal decoder, solve its open asymptotic questions or reproduce its original MPI/Sherlock/LPS experiments. Restoring a worker is modeled as a unit-cost action with fresh output. Real recovery latency, stale gradients, correlated production failures and actual optimization trajectories are unmeasured. Lower coefficient error does not guarantee faster training or smaller actual gradient error. No general guarantee for greedy or for these four graphs is asserted.

Website/public release pending at time of this sealed findings file; later publication receipts live separately. SourcePDF/identity/contact pages/QA remain private; paper/coauthor attribution and source hashes are public. No email sent.
