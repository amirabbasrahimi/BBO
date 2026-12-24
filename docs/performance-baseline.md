# BBO performance baseline

Status: measured on the MATLAB-aligned reference implementation
Measurement date: 2026-12-25

## Environment

- Host: `amirabbas-legion`
- CPU: Intel Core i7-10750H @ 2.60 GHz (6 cores / 12 threads)
- OS/kernel: Linux x86_64, kernel `7.0.0-56-generic`
- Python: 3.11.9
- NumPy: 2.4.6
- Implementation: current `algorithms/bbo.py` MATLAB-aligned reference
- RNG path: NumPy legacy global random module (`rng=np.random`), matching `run_experiments.py`

## Timing workload

A deterministic Sphere objective was evaluated with:

- Dimension: 30
- Population: 30
- Iterations: 500
- Independent timing repetitions: 5
- Seed reset before each run: `20261225 + repetition_index`

Observed wall-clock times (seconds):

`2.542832, 2.478980, 2.458629, 2.513049, 2.571654`

- Mean: **2.513029 s**
- Minimum: **2.458629 s**
- Maximum: **2.571654 s**

These are local reference measurements, not cross-machine performance claims. They are a comparison baseline only; use the same host, Python/NumPy versions, objective, seeds and workload when measuring future variants.

## cProfile observation

One additional profiled run took 3.080 s under profiler instrumentation and recorded 603,944 function calls. The largest visible avoidable Python-level overhead was:

- `builtins.hasattr`: 378,466 calls, 0.477 s cumulative/tottime in the profiled run.

This comes from repeatedly checking whether the RNG exposes `.integers` or `.randint` inside the nested update loops. A future optimized variant can resolve the integer-sampling method once before entering the loops, then call the same method at the same points. This should preserve the random stream and draw order, but it must be proven with the scripted-RNG regression test and fixed-seed differential tests.

Other notable costs included objective evaluation (15,030 calls) and repeated fitness sorting / architect membership checks (about 5,435 calls each). Sorting cannot simply be moved out of the individual loop: MATLAB recalculates the architect set for each individual, and accepted fitness changes can affect subsequent ordering during the same iteration.

## Optimization constraints

Do not change the reference implementation based on this profile. Use these findings to guide a separately versioned optimized implementation. Any candidate must:

1. Preserve the reference implementation and all existing baseline tests.
2. Match deterministic scripted-RNG traces, including objective evaluation order and rejected-position mutation semantics.
3. Match fixed-seed outputs exactly when the same RNG API is used and the proposed change is claimed to be behavior-preserving.
4. Report repeated wall-clock measurements and solution-quality results on the same workloads.
5. Keep new experiment output separate from the reference `results/` directory.

Profiler timings are instrumented and must not be compared directly with unprofiled wall-clock timings.


## First optimized-variant comparison

An experimental implementation was added as `algorithms/bbo_optimized.py`. It resolves the RNG integer-sampling method (`integers` or `randint`) once before the update loops instead of calling `hasattr` for every integer draw. The reference `algorithms/bbo.py` was not modified.

Paired, alternating-order measurements on the same host/workload used seven seeds (`8000` through `8006`):

- Reference times (s): `2.389227, 2.391138, 2.595960, 2.578392, 2.552203, 2.380009, 2.371402`
- Optimized times (s): `1.824903, 1.768314, 1.808911, 1.789808, 1.857992, 1.865106, 1.847176`
- Reference mean: **2.465476 s**
- Optimized mean: **1.823173 s**
- Speedup ratio: **1.352x** (35.23% more throughput)
- Mean runtime reduction: **26.05%**
- Exact outputs: **7/7 seeds matched** (best position, best fitness and complete convergence curve).

This is an encouraging local microbenchmark, not yet a broad performance claim. The objective is cheap Sphere, so the result emphasizes optimizer overhead. More expensive objective functions may show a smaller end-to-end gain. Keep the optimized function experimental until broader benchmarks and regression checks are complete.


## Quick full-suite differential check

The reference and optimized functions were also paired over all 23 local benchmark functions with population 12, 40 iterations and two runs per function (46 runs per implementation), using the experiment runner's seed schedule and legacy global RNG. Best positions, best fitness values and complete convergence curves matched exactly in **46/46** paired runs. Aggregate elapsed time was 2.713083 s for the reference and 2.147910 s for the optimized variant. This is a quick integration check, not a substitute for the full 30-run experiment configuration.
