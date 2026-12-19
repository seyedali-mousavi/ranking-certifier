# Certifying Pairwise Rankings Under Representation Mixtures in Functional Connectomics

**Seyed Ali Mousavi · Majid Badieirostami**  
School of Electrical and Computer Engineering, College of Engineering, University of Tehran

[**Play the interactive demo**](https://seyedali-mousavi.github.io/ranking-certifier/#simplex) · [Grid experiment](https://seyedali-mousavi.github.io/ranking-certifier/#counterexample) · [MICrONS tables](https://seyedali-mousavi.github.io/ranking-certifier/#microns) · [Python verifier](code/certifier.py) · [CSV results](results/) · [Offline HTML](https://raw.githubusercontent.com/seyedali-mousavi/ranking-certifier/main/index.html)

**Can the winner of a similarity search change even when all three feature maps agree?** Yes. Mixing features before computing Pearson correlations changes both the numerator and the normalization. An exact sign test can prove one candidate wins for every allowed mixture or exhibit a mixture that reverses the order.

[![Animated synthetic example showing that a grid with denominator 20 misses a narrow interior reversal while denominator 21 samples the center](assets/simplex.gif)](https://seyedali-mousavi.github.io/ranking-certifier/#simplex)

*The animation is a constructed example. On the measured benchmark, the 231-point grid found all 499 observed reversals.* [Open the live simplex](https://seyedali-mousavi.github.io/ranking-certifier/#simplex) and try adjusting the denominator. The demo plays automatically unless reduced motion is enabled. Touch a control to pause.

## What changes in measured mouse visual cortex responses?

Across **2,360 neurons, 144 queries and 1,787 constructed comparisons** from MICrONS, checking just the three individual maps missed 15 reversals. Even retaining at least 90% of the original map weight allowed 82 rankings to reverse. Comparisons can share neurons. These counts describe the benchmark and do not estimate biological prevalence.

[![Measured edge case for one query and two candidate neurons](assets/edge-witness.png)](code/check.py)

For query 582390 and candidates 230667 and 264917 the signed gap is negative at all three vertices. At weights (0, 0.05, 0.95) it becomes positive by about 0.000031. A sign reversal this small need not be practically important. [Inspect the six tolerance bands](results/sensitivity.csv) or [change the allowed mixture](results/restricted.csv).

## What does a certificate cost?

| Method | Reversals | Strictly stable proofs | Unresolved | Median ms |
|---|---:|---:|---:|---:|
| Grid | 499 | 0 | 1,288 | 12.54 |
| Edge search | 499 | 0 | 1,288 | 12.36 |
| Interval, full | 499 | 1,288 | 0 | 384.80 |
| Hybrid, full | 499 | 1,288 | 0 | 83.72 |

[![Subtriangle visits and median time per pass](assets/benchmark.png)](results/timings.csv)

The hybrid visited **11,239 vs 70,491** subtriangles, 84.1% fewer than interval alone. Across five passes the median speedup relative to interval was **4.60×**. Grid search was faster but cannot certify stability. With a 231-visit cap the hybrid left one comparison unresolved. The full cap was 75,000 visits per comparison.

[All eight methods](results/methods.csv) · [Five timings per method](results/timings.csv) · [Missed reversals by grid](results/grid.csv) · [Verification receipt](receipt.json)

In the CSV, Open means unresolved and KiB refers to peak traced allocation. Euclidean* uses a different ranking rule.

## Why a finer grid still needs a proof

[![Three weights, 231 samples and a missed center pocket in the constructed example](assets/grid-trap.png)](https://seyedali-mousavi.github.io/ranking-certifier/#counterexample)

There are three weights. The dimension d ≥ 7 refers to feature coordinates. For the constructed example the sign equals the sign of **q(w) = ‖w‖² − 167/500**. Its minimum is 1/1000 on the denominator-20 grid, 83/500 on the boundary and −1/1500 at the center. The live example uses a special analytic minimum. The general [hybrid verifier](code/certifier.py) encloses five quadratic forms and applies a joint degree-six sign test when applicable.

## Check the evidence locally

Download this repository and run `python -B code/check.py` with Python 3.10 or later. No third-party packages are needed. The [check script](code/check.py) validates the receipt digest, recomputes the measured witness with integer arithmetic, tests both synthetic grids and reconciles timing medians and table totals. It uses one measured example and aggregate results. The full neural dataset and all 1,787 sets of coefficients are not redistributed.

[Data documentation](https://bossdb-open-data.s3.amazonaws.com/iarpa_microns/minnie/functional_data/functional_connectomics/node_and_edge_properties/v1/readme_v1.md) · [Original study by Ding et al.](https://doi.org/10.1038/s41586-025-08840-3) · [Citation and schema](https://seyedali-mousavi.github.io/ranking-certifier/#repro)

Research manuscript companion. No conference acceptance or publication is implied.

