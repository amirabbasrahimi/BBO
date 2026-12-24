# Visual results and performance comparison

This page collects the visual evidence from the completed Python reference-versus-optimized validation and the archived BBO convergence experiment.

## Reference vs optimized — full paired validation

**Configuration:** 23 local classical benchmark functions (F1–F23), 30 paired runs per function, population 30, 500 iterations, identical NumPy legacy RNG seed per pair, alternating execution order.

| Validation metric | Result |
|---|---:|
| Exact output matches | **690/690 (100%)** |
| Aggregate speedup | **1.240×** |
| Aggregate runtime reduction | **19.33%** |
| Functions with lower optimized mean runtime | **23/23** |

### Mean runtime by function

Each bar shows the mean wall-clock runtime across 30 paired runs for that implementation.

![Mean runtime comparison for all 23 benchmark functions](../results/optimized-comparison/full-2026-12-25/runtime_comparison.png)

### Runtime reduction by function

Per-function reduction is calculated from the ratio of the two per-function mean runtimes. The dashed line marks the aggregate reduction calculated from total runtimes across all 690 pairs.

![Runtime reduction by benchmark function](../results/optimized-comparison/full-2026-12-25/runtime_reduction_by_function.png)

### Distribution of paired speedups

Each box summarizes the 30 per-run ratios (reference runtime divided by optimized runtime). Values above 1.0× indicate that the optimized implementation was faster for that paired run. The aggregate speedup is shown separately; it is not the arithmetic mean of the per-run ratios. Outlier markers are hidden in the box plot for readability; the raw paired runtimes remain available in the CSV.

![Distribution of paired speedup ratios](../results/optimized-comparison/full-2026-12-25/paired_speedup_distribution.png)

### Exact output parity

Each cell represents one paired run for a benchmark function. All 690 pairs matched exactly in best position, best fitness and the complete convergence curve.

![Exact match matrix for 690 paired runs](../results/optimized-comparison/full-2026-12-25/exact_match_matrix.png)

Detailed per-function statistics, raw records and experiment limitations are available in the [full validation report](full-validation-results.md). The [raw paired CSV](../results/optimized-comparison/full-2026-12-25/raw_paired_runs.csv) and [per-function summary CSV](../results/optimized-comparison/full-2026-12-25/summary_by_function.csv) are also available.

## BBO convergence profiles — reference implementation

The following 23 plots are the mean best-fitness convergence curves from the archived reference `bbo()` experiment: 30 independent runs per function, population 30 and 500 iterations. They are **not** per-run plots and do **not** represent a separate reference-versus-optimized convergence comparison. The full paired validation above established exact equality of the complete convergence curves between the two implementations for every paired run.

<table>
<tr><td align="center"><a href="../results/plots/convergence_F1.png"><img src="../results/plots/convergence_F1.png" alt="Mean convergence curve for F1" width="300"></a><br><strong>F1</strong></td><td align="center"><a href="../results/plots/convergence_F2.png"><img src="../results/plots/convergence_F2.png" alt="Mean convergence curve for F2" width="300"></a><br><strong>F2</strong></td><td align="center"><a href="../results/plots/convergence_F3.png"><img src="../results/plots/convergence_F3.png" alt="Mean convergence curve for F3" width="300"></a><br><strong>F3</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F4.png"><img src="../results/plots/convergence_F4.png" alt="Mean convergence curve for F4" width="300"></a><br><strong>F4</strong></td><td align="center"><a href="../results/plots/convergence_F5.png"><img src="../results/plots/convergence_F5.png" alt="Mean convergence curve for F5" width="300"></a><br><strong>F5</strong></td><td align="center"><a href="../results/plots/convergence_F6.png"><img src="../results/plots/convergence_F6.png" alt="Mean convergence curve for F6" width="300"></a><br><strong>F6</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F7.png"><img src="../results/plots/convergence_F7.png" alt="Mean convergence curve for F7" width="300"></a><br><strong>F7</strong></td><td align="center"><a href="../results/plots/convergence_F8.png"><img src="../results/plots/convergence_F8.png" alt="Mean convergence curve for F8" width="300"></a><br><strong>F8</strong></td><td align="center"><a href="../results/plots/convergence_F9.png"><img src="../results/plots/convergence_F9.png" alt="Mean convergence curve for F9" width="300"></a><br><strong>F9</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F10.png"><img src="../results/plots/convergence_F10.png" alt="Mean convergence curve for F10" width="300"></a><br><strong>F10</strong></td><td align="center"><a href="../results/plots/convergence_F11.png"><img src="../results/plots/convergence_F11.png" alt="Mean convergence curve for F11" width="300"></a><br><strong>F11</strong></td><td align="center"><a href="../results/plots/convergence_F12.png"><img src="../results/plots/convergence_F12.png" alt="Mean convergence curve for F12" width="300"></a><br><strong>F12</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F13.png"><img src="../results/plots/convergence_F13.png" alt="Mean convergence curve for F13" width="300"></a><br><strong>F13</strong></td><td align="center"><a href="../results/plots/convergence_F14.png"><img src="../results/plots/convergence_F14.png" alt="Mean convergence curve for F14" width="300"></a><br><strong>F14</strong></td><td align="center"><a href="../results/plots/convergence_F15.png"><img src="../results/plots/convergence_F15.png" alt="Mean convergence curve for F15" width="300"></a><br><strong>F15</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F16.png"><img src="../results/plots/convergence_F16.png" alt="Mean convergence curve for F16" width="300"></a><br><strong>F16</strong></td><td align="center"><a href="../results/plots/convergence_F17.png"><img src="../results/plots/convergence_F17.png" alt="Mean convergence curve for F17" width="300"></a><br><strong>F17</strong></td><td align="center"><a href="../results/plots/convergence_F18.png"><img src="../results/plots/convergence_F18.png" alt="Mean convergence curve for F18" width="300"></a><br><strong>F18</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F19.png"><img src="../results/plots/convergence_F19.png" alt="Mean convergence curve for F19" width="300"></a><br><strong>F19</strong></td><td align="center"><a href="../results/plots/convergence_F20.png"><img src="../results/plots/convergence_F20.png" alt="Mean convergence curve for F20" width="300"></a><br><strong>F20</strong></td><td align="center"><a href="../results/plots/convergence_F21.png"><img src="../results/plots/convergence_F21.png" alt="Mean convergence curve for F21" width="300"></a><br><strong>F21</strong></td></tr>
<tr><td align="center"><a href="../results/plots/convergence_F22.png"><img src="../results/plots/convergence_F22.png" alt="Mean convergence curve for F22" width="300"></a><br><strong>F22</strong></td><td align="center"><a href="../results/plots/convergence_F23.png"><img src="../results/plots/convergence_F23.png" alt="Mean convergence curve for F23" width="300"></a><br><strong>F23</strong></td><td></td></tr>
</table>

## Scope and interpretation

- The benchmark set here is the project's local classical F1–F23 collection. It is not the CEC 2017 F1–F30 or CEC 2022 F1–F12 suite used in the original BBO paper.
- Exact equality is established between the two Python implementations under the same NumPy RNG stream. It does not establish bit-for-bit equivalence with MATLAB runtime/RNG.
- Runtime measurements are specific to the recorded host, Python/NumPy versions and workload; they are not universal performance guarantees.
- The MATLAB-aligned `bbo()` remains the reference/default implementation. `bbo_optimized()` remains a separately callable optimized variant.
