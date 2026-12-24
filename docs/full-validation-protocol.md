# Full reference-versus-optimized validation protocol

The full comparison runner is `scripts/compare_reference_optimized.py`.

Default experiment: 23 local classical benchmark functions, 30 paired runs per function, population 30, 500 iterations, and seed schedule `42 + function_index*1000 + run_index_zero_based`. Both implementations use the legacy global NumPy RNG and receive the same seed. Execution order alternates by run to reduce systematic timing bias.

For every pair, the runner compares best position, best fitness and the entire convergence curve exactly. It records per-implementation fitness, runtime, absolute fitness difference and exact-match status. It then produces per-function mean, median, sample standard deviation, best/worst fitness, paired delta, exact-match rate, mean runtime, speedup ratio and runtime reduction. Raw paired records are flushed after each run; the runner can resume from an existing raw CSV when metadata configuration matches.

Outputs are written to a new versioned directory under `results/optimized-comparison/`, never over the baseline experiment results. A full run is considered complete only when 690/690 paired records exist and all required comparisons have been checked. The local F1–F23 suite is not the CEC 2017/CEC 2022 suite used in the original BBO paper.


## Completed run

The full configuration completed on 2026-12-25 with 690/690 exact output matches and an aggregate runtime reduction of 19.33%. See [full validation results](full-validation-results.md) and the raw artifacts under `results/optimized-comparison/full-2026-12-25/`.
