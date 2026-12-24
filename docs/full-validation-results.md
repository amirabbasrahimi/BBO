# Full reference-versus-optimized validation results

Status: **completed successfully**
Run date: 2026-12-25
Host: `amirabbas-legion`
Source commit recorded by runner: `9745032552e4bf4e835f5664f819a7a83559d245`

## Executive result

- Paired comparisons: **690/690**.
- Exact output matches: **690/690 (100.0%)**.
- Aggregate speedup (total reference runtime / total optimized runtime): **1.240×**.
- Aggregate runtime reduction: **19.33%**.
- Per-function mean runtime: optimized was faster on **23/23 functions**.

## Configuration

| Parameter | Value |
|---|---:|
| Benchmark suite | Local classical F1–F23 |
| Runs per function | 30 |
| Population | 30 |
| Iterations | 500 |
| Base seed | 42 |
| Paired runs | 690 |
| RNG | NumPy legacy global `np.random` |
| Pairing | Identical seed per pair; execution order alternates |

For each pair, the runner reset the same seed before each implementation and compared the best position, best fitness, and complete convergence curve using exact equality. Raw records were flushed after every pair.

## Per-function timing results

| Function | Reference mean (s) | Optimized mean (s) | Speedup | Runtime reduction | Exact matches |
|---|---:|---:|---:|---:|---:|
| F1 | 2.522 | 1.926 | 1.310× | 23.65% | 30/30 |
| F2 | 2.511 | 1.928 | 1.302× | 23.21% | 30/30 |
| F3 | 2.477 | 1.945 | 1.273× | 21.47% | 30/30 |
| F4 | 2.305 | 1.755 | 1.313× | 23.86% | 30/30 |
| F5 | 2.584 | 1.997 | 1.294× | 22.71% | 30/30 |
| F6 | 2.329 | 1.793 | 1.299× | 23.02% | 30/30 |
| F7 | 2.579 | 1.974 | 1.307× | 23.46% | 30/30 |
| F8 | 2.305 | 1.761 | 1.309× | 23.60% | 30/30 |
| F9 | 2.411 | 1.842 | 1.309× | 23.59% | 30/30 |
| F10 | 2.522 | 1.960 | 1.287× | 22.28% | 30/30 |
| F11 | 2.511 | 1.951 | 1.287× | 22.31% | 30/30 |
| F12 | 2.727 | 2.174 | 1.254× | 20.28% | 30/30 |
| F13 | 2.795 | 2.231 | 1.253× | 20.18% | 30/30 |
| F14 | 2.529 | 2.467 | 1.025× | 2.45% | 30/30 |
| F15 | 0.663 | 0.578 | 1.147× | 12.78% | 30/30 |
| F16 | 0.303 | 0.260 | 1.166× | 14.23% | 30/30 |
| F17 | 0.313 | 0.269 | 1.163× | 14.01% | 30/30 |
| F18 | 0.325 | 0.282 | 1.154× | 13.33% | 30/30 |
| F19 | 0.851 | 0.772 | 1.102× | 9.26% | 30/30 |
| F20 | 1.048 | 0.910 | 1.152× | 13.16% | 30/30 |
| F21 | 0.935 | 0.842 | 1.111× | 9.97% | 30/30 |
| F22 | 1.091 | 0.998 | 1.093× | 8.53% | 30/30 |
| F23 | 1.302 | 1.215 | 1.072× | 6.68% | 30/30 |

## Environment and provenance

- Python: `3.11.9`
- NumPy: `2.4.6`
- Platform: `Linux-7.0.0-56-generic-x86_64-with-glibc2.39`
- Source SHA-256 manifest: `{'algorithms/bbo.py': '8f48ac81c64e84e0d371377e140a172099554d9150587dccf06d54f723f863e2', 'algorithms/bbo_optimized.py': 'a99b1a318a517e0cbac716c6bf9019b9a26650382654c7a93f7b7b903e36968a'}`

## Interpretation and limitations

- This is a paired implementation-equivalence and runtime experiment for the local classical F1–F23 suite. It is **not** a reproduction of the paper’s CEC 2017 or CEC 2022 experiments.
- Exact equality here is between the Python MATLAB-aligned reference implementation and its separately implemented optimized Python variant under the same NumPy RNG stream. It does **not** establish bit-for-bit equivalence with MATLAB runtime/RNG.
- Runtime measurements are specific to the recorded host, Python/NumPy versions, and workload. They are not universal speedup guarantees.
- The timing order alternated within each seed pair to reduce systematic order bias; OS scheduling, thermal state, and background load can still affect wall-clock measurements.
- F7 includes stochastic objective noise; identical legacy RNG seeding and call order were retained for the paired comparison.
- The optimized implementation remains a separately callable variant. This experiment does not switch the default reference API or change the MATLAB-aligned baseline.

## Reproducibility artifacts

- `results/optimized-comparison/full-2026-12-25/raw_paired_runs.csv` — all 690 paired records.
- `results/optimized-comparison/full-2026-12-25/summary_by_function.csv` — per-function fitness and runtime statistics.
- `results/optimized-comparison/full-2026-12-25/experiment_metadata.json` — run configuration, environment, source hashes and aggregate metrics.
- `results/optimized-comparison/full-2026-12-25/runtime_by_function.png` — runtime comparison plot.
- Runner: `scripts/compare_reference_optimized.py`.

## Visualizations

See the [visual results and convergence gallery](visual-results.md) for rendered runtime comparisons, per-function speedups, paired speedup distributions, exact-match coverage and the 23 reference convergence plots.
