# Experimental methodology

The archived experiment uses 23 benchmark functions (F1–F23), 30 independent runs per function, a population size of 30, and 500 iterations per run. This produces 690 run records.

The result bundle contains:
- `results/raw_runs.csv`: per-run records
- `results/summary_by_function.csv`: per-function descriptive statistics
- `results/experiment_metadata.json`: configuration and timing metadata
- `results/plots/`: convergence plots

The summary statistics should be recomputed from raw records when validating a new result bundle. Benchmark functions have different scales and properties; raw objective values should not be compared across unrelated functions as a single ranking.

The [visual results page](visual-results.md) presents the archived convergence curves and the separate paired reference-versus-optimized performance comparison.
