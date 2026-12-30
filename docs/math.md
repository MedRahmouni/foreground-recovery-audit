# What the rounded record permits

Assume the same binary foreground, threshold and unweighted domain for all pooled fields. Each of 22 full grids contributes 9,216,000 sites once. Treat the four-place displays as direct rounding of exact fractions. This is conditional mathematics. Intermediate floating-point operations and tie behavior cannot be recovered from the displays.

Write T for TN, P for FP and N for 202,752,000. Nearest ties-to-even gives accuracy in [0.99695, 0.99705]. Specificity at least 0.99995 gives P ≤ floor(N/20000) = 10,137, the manuscript's conservative ceiling. A single TP would imply precision at least 1/10,138, already above 0.00005. Thus TP = 0. This permits positives entirely on background.

Accuracy now equals T/N. Take the ceiling and floor of the endpoints multiplied by N. For every integer T in [202133607, 202153881], choose any integer P from zero through floor(T/19999 − ε), where ε = 10⁻⁸ follows from T/(T+P+ε) ≥ 19999/20000. FN = N − T − P stays positive. All remaining pooled displays follow directly. Summing those row lengths yields 204,943,689 matrices. The cap increases with T, so the two extreme T values and their minimum and maximum P attain all marginal endpoints. See [rescored hypothetical matrices](../tables/witnesses.csv). Those counts are examples only.

Foreground prevalence is FN/N, about 0.290015% to 0.305000%. Its complement is both background prevalence and all-background accuracy, about 99.695000% to 99.709985%. Paired advantage over the model is P/N, at most 0.004986 percentage points. Subtracting independent endpoints would lose the pairing.

## Case constraint and alternatives

A double-empty volume contributes one, which alone would force a mean of at least 1/22. Each nonempty union contributes at most 0.00001 with TP zero. Every feasible pooled matrix admits a partition with all unions nonempty. Divide errors as evenly as possible over the grids, allocate P of those sites as FP and the rest as FN, then fill with TN. Each grid has ample capacity. This proves existence only. Neither positive reference in every case nor actual per-case counts follow. Unsmoothing makes nonempty case Dice exactly zero and leaves empty cases convention-dependent. Pooled F1 carries no such case reduction.

* Defined precision requires P ≥ 1 and lowers maximum FN by one.
* Half-up opens the upper accuracy endpoint and excludes precision ties at the upper edge. The integer extrema remain unchanged.
* Removing ε admits one extra nearest-rounding matrix at an exact specificity tie. In binary floating arithmetic the small addition can disappear at this scale.
* Truncation requires accuracy in [0.9970, 0.9971) and specificity exactly one. Standard ratios permit P = 0 and FN from 587,981 through 608,256. Positive exact ε makes that specificity impossible.

[MaskTally output](../results/masktally.json) records API status, indices in evaluation row order, supported constraints, bounds and warnings. Adjusted runs include smoothed case Dice. Standard and unadjusted truncation use only pooled fields. [Independent calculations](../results/independent.json) derive intervals, counts of matrices, paired gains and witnesses using Python integers and fractions. The solver is specialized to this display pattern. Neither implementation recovers probabilities or historical predictions.
