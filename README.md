# Beaver Behavior Optimizer (BBO)

A Python fork/continuation of the released MATLAB Beaver Behavior Optimizer (BBO), with a MATLAB-aligned reference implementation and reproducible experiments.

> **Research note:** This repository documents an algorithm-level Python implementation. It does not claim bit-for-bit numerical equivalence with MATLAB. MATLAB and NumPy may generate different random streams even when initialized with the same seed.

## Features

- MATLAB-aligned reference implementation (`bbo`)
- Experimental behavior-preserving optimized variant (`bbo_optimized`)
- Benchmark suite F1–F23
- Repeated experiments with configurable population, iterations, and random seeds
- Raw per-run results and per-function summary statistics
- Convergence plots
- Unit tests and continuous integration

## Installation

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\\Scripts\\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run experiments

Quick validation:

```bash
python run_experiments.py --quick
```

Full experiment (23 functions, 30 independent runs, population 30, 500 iterations):

```bash
python run_experiments.py
```

Outputs are written to `results/`:
- `raw_runs.csv`
- `summary_by_function.csv`
- `experiment_metadata.json`
- `plots/`

## Run the example

```bash
python -m examples.sphere_optimization
```

## Reproducibility

Pass a `numpy.random.Generator` to the optimizer through its `rng` argument. The experiment runner also seeds NumPy's legacy global random state because benchmark F7 uses `np.random.rand()` internally. F7 is stochastic at objective-evaluation level; results should be interpreted accordingly.

## Algorithm and experimental notes

See:
- [MATLAB-aligned baseline and future optimization policy](docs/matlab-aligned-baseline.md)
- [Measured performance baseline](docs/performance-baseline.md)
- [Optimized variant and parity results](docs/optimized-variant.md)
- [Algorithm overview](docs/algorithm.md)
- [Experimental methodology](docs/experiments.md)
- [MATLAB comparison limitations](docs/matlab-comparison.md)

The committed results are the output of the experiment configuration recorded in `results/experiment_metadata.json`. They are provided as a reproducibility reference, not as a guarantee that every machine will produce identical floating-point values.

## Benchmark suite

The repository includes a classical 23-function benchmark suite (F1–F23), combining scalable numerical test functions with fixed-dimensional global-optimization problems. This is **not** the CEC 2017 F1–F30 or CEC 2022 F1–F12 benchmark suite used in the original BBO paper; results from these different suites must not be presented as a reproduction of the paper's CEC experiments. See [benchmark validation](docs/benchmark-validation.md) for function identities, domains, reference optima, provenance, and validation status.

The Python implementation was prepared by the project maintainer with AI assistance; it was not supplied by the instructor. These are established numerical test problems, and this repository does not claim authorship of their underlying mathematical definitions.

The root-level MIT license applies to the project-authored Python implementation in this repository, including the benchmarks/benchmark_functions.py module. It does not grant redistribution rights for separate upstream MATLAB source archives, CEC benchmark packages, datasets, or compiled binaries. Those materials must be reviewed under their own license terms before redistribution.

Function F7 includes a random additive term during each objective evaluation. This stochastic behavior is retained and should be considered when interpreting its results.

## Reference

K. Ouyang et al., “Beaver behavior optimizer: A novel metaheuristic algorithm for solar PV parameter identification and engineering problems,” *Journal of Advanced Research*, 2026.

DOI: https://doi.org/10.1016/j.jare.2025.09.001

Original MATLAB implementation: https://github.com/oykc1234/BBO
