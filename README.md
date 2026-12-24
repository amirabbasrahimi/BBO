# Beaver Behavior Optimizer (BBO) — Python Port

A MATLAB-aligned Python implementation and experimental continuation of the Beaver Behavior Optimizer (BBO). This project is maintained in the `python-port` branch of the GitHub fork of the original authors' repository.

> **Upstream project:** [oykc1234/BBO](https://github.com/oykc1234/BBO) — the original MATLAB implementation published by the BBO authors. This Python branch does not replace or claim authorship of the original algorithm. See [upstream attribution and licensing](docs/upstream-attribution-and-licensing.md).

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

## Visual performance results

The full paired validation covered 23 functions × 30 paired runs (690 comparisons), with **100% exact output parity**, **1.240× aggregate speedup**, and **19.33% aggregate runtime reduction**. The optimized variant had a lower mean runtime on all 23 functions.

![Mean runtime comparison: MATLAB-aligned reference vs optimized variant](results/optimized-comparison/full-2026-12-25/runtime_comparison.png)

![Runtime reduction by benchmark function](results/optimized-comparison/full-2026-12-25/runtime_reduction_by_function.png)

See the [complete visual gallery](docs/visual-results.md) for paired speedup distributions, the 690-run exact-match matrix, and all 23 reference convergence plots. Detailed methods and limitations are documented in the [full validation report](docs/full-validation-results.md).

## Algorithm and experimental notes

See:
- [MATLAB-aligned baseline and future optimization policy](docs/matlab-aligned-baseline.md)
- [Measured performance baseline](docs/performance-baseline.md)
- [Optimized variant and parity results](docs/optimized-variant.md)
- [Full reference-versus-optimized validation protocol](docs/full-validation-protocol.md)
- [Completed full validation results and reproducibility artifacts](docs/full-validation-results.md)
- [Visual performance results and convergence gallery](docs/visual-results.md)
- [Algorithm overview](docs/algorithm.md)
- [Experimental methodology](docs/experiments.md)
- [MATLAB comparison limitations](docs/matlab-comparison.md)

The committed results are the output of the experiment configuration recorded in `results/experiment_metadata.json`. They are provided as a reproducibility reference, not as a guarantee that every machine will produce identical floating-point values.

## Benchmark suite

The repository includes a classical 23-function benchmark suite (F1–F23), combining scalable numerical test functions with fixed-dimensional global-optimization problems. This is **not** the CEC 2017 F1–F30 or CEC 2022 F1–F12 benchmark suite used in the original BBO paper; results from these different suites must not be presented as a reproduction of the paper's CEC experiments. See [benchmark validation](docs/benchmark-validation.md) for function identities, domains, reference optima, provenance, and validation status.

The Python implementation was prepared by the project maintainer with AI assistance; it was not supplied by the instructor. These are established numerical test problems, and this repository does not claim authorship of their underlying mathematical definitions.

The root-level MIT license is intended for project-authored Python implementation, benchmark implementation, tests, and documentation in this branch. It does not grant rights to the upstream MATLAB source or other third-party materials. The upstream repository currently has no detected LICENSE file; do not infer an upstream license from this project’s MIT license. See [upstream attribution and licensing](docs/upstream-attribution-and-licensing.md) before redistribution or commercial reuse.

Function F7 includes a random additive term during each objective evaluation. This stochastic behavior is retained and should be considered when interpreting its results.

## Reference and upstream

K. Ouyang et al., “Beaver behavior optimizer: A novel metaheuristic algorithm for solar PV parameter identification and engineering problems,” *Journal of Advanced Research*, 84 (2026), 525–555.

DOI: https://doi.org/10.1016/j.jare.2025.09.001

- Original authors’ repository: https://github.com/oykc1234/BBO
- This GitHub fork: https://github.com/amirabbasrahimi/BBO
- Python implementation branch: `python-port`

Please cite the original paper when referring to the BBO algorithm and cite this repository when using this Python implementation.
