# MATLAB-aligned Python baseline

Status: adopted project direction
Decision date: 2026-12-24

## 1. Project direction

The primary Python line is a fork/continuation of the authors' released MATLAB BBO implementation. The goal of the reference implementation is to preserve the MATLAB algorithm's structure, update order, branch behavior, random-call placement, boundary handling, greedy acceptance and convergence bookkeeping.

This is not a request to reinterpret or redesign the algorithm directly from the paper. The paper remains an important scientific reference, but the released MATLAB source is the implementation-level source of truth for the baseline port.

Optimization and algorithmic improvement belong to later, explicitly separated versions. They must not silently alter the MATLAB-aligned reference implementation.

## 2. Source hierarchy and inspected evidence

The following local university directory was inspected and is retained as a read-only reference:

`/home/amirabbas/Desktop/UNI-Master/Advanced Algorithm/BBO_University_Submission_MATLAB_Aligned`

Its `ALGORITHM_PARITY.md` documents the intended correspondence to `CEC2017/BBO.m` and `CEC2022/BBO.m`.

Observed SHA-256 for all three Python algorithm copies below is identical:

`8f48ac81c64e84e0d371377e140a172099554d9150587dccf06d54f723f863e2`

- University reference: `algorithms/bbo.py`
- University packaged submission: `BBO_University_Final_Submission/algorithms/bbo.py`
- Active development fork: `beaver-behavior-optimizer-github-ready-v2/beaver-behavior-optimizer-sha256/algorithms/bbo.py`

The upstream MATLAB archive was also inspected. Its CEC2017 and CEC2022 `BBO.m` files are byte-identical (3,503 bytes; SHA-256 `6b72d85ac96251c3d831327bc2558f9f60d7df308ac7599ecb2d99684756a545`).

The current Python algorithm source is therefore already the same source file as the university MATLAB-aligned implementation. No algorithm-source copy or rewrite is needed at this checkpoint.

## 3. MATLAB behaviors to preserve in the reference implementation

- Initialization uses the MATLAB population/coordinate random draw ordering. Python creates a `(dimension, population)` random matrix and transposes it to preserve the intended column-major draw assignment.
- The phase factor is `sin((pi / 2) * t / Max_iteration)`.
- A separate strict `rand < E` phase decision is made for each individual.
- Exploitation updates each coordinate in-place, selects a different population member, and uses two independent uniform random values.
- Exploration sorts current fitness and chooses `round(N * 0.25)` architects using positive MATLAB-style rounding (`floor(x + 0.5)`).
- Architects may select themselves, as the MATLAB code permits.
- Non-architects make a per-coordinate choice between learning from an architect and Gaussian disturbance.
- Individuals are processed sequentially. Clipping, objective evaluation, greedy fitness acceptance and best-solution update occur immediately after each individual update.
- Important MATLAB behavior: a candidate position is mutated in-place before evaluation and is **not rolled back** when its new fitness is worse. In that case the stored fitness remains unchanged while the population position remains changed. Later individuals can therefore learn from a position whose stored fitness describes its previous position. This apparent position/fitness mismatch is part of the released source behavior and must be preserved in the reference port.
- The convergence curve stores the best-so-far value once per iteration.

These details are part of the baseline's behavioral contract. Refactors that change random draw order, evaluation order, in-place update semantics, rejected-position rollback, tie handling or acceptance timing require explicit parity review.

## 4. MATLAB parity versus bitwise reproducibility

The target is algorithm-level and source-structure parity, not bit-for-bit equality between MATLAB and NumPy. MATLAB and NumPy use different random-number implementations, seed initialization and normal variate generation. Equal integer seeds do not imply equal random sequences.

The experiment runner uses `np.random.seed(...)` and passes the NumPy legacy global random module to `bbo()`. This is important because F7 consumes random values inside objective evaluation, sharing the run's stream. Do not casually switch the reference experiment path to `default_rng`, a per-objective RNG, vectorized sampling or a different initialization layout: those changes alter reproducibility and/or random-call order.

A true numerical trace comparison requires identical pre-generated random variates or a compatible MATLAB RNG implementation, followed by comparison of intermediate populations, phase decisions, selected indices, objective calls and accepted updates.

## 5. Benchmark suite is a separate concern

The university directory is a reference for algorithm structure and experiment-runner conventions. Do not copy its benchmark module over the active fork wholesale.

The active fork contains three separately validated benchmark corrections:

- F16 Six-Hump Camel: coordinate bounds `[-3, 3] x [-2, 2]`.
- F17 Branin-Hoo: coordinate bounds `[-5, 10] x [0, 15]`.
- F20 Hartmann 6: corrected P coefficient `0.1451` (the university snapshot had `0.1415`).

These corrections improve the classical benchmark definitions; they do not change the BBO algorithm's MATLAB alignment. The local F1-F23 collection is not the CEC 2017/CEC 2022 suite used in the paper. See `benchmark-validation.md`.

## 6. Versioning and future optimization policy

Keep the current MATLAB-aligned `algorithms/bbo.py` as the reference baseline. Do not optimize it in-place in a way that changes behavior.

For a future optimized version:

1. Preserve the reference implementation and its tests.
2. Add a separately named optimized implementation/module or a clearly versioned implementation selected explicitly by the caller.
3. Keep the public input/output contract compatible where practical.
4. Add differential tests using controlled random streams or deterministic injected random values; compare per-step populations and fitness, not only final scores.
5. Benchmark runtime, memory and solution quality over the same functions, seeds, populations and iteration budgets.
6. Report any behavior-changing optimization as an algorithm variant, not as a transparent refactor.
7. Retain the original results as baseline evidence; write new results to a separate, versioned output location.

Potential safe early work includes profiling, reducing repeated allocations where random/evaluation order can be preserved, improving tests and documentation, and adding benchmark harnesses. Vectorization, parallel evaluation, altered random streams, caching objectives, or changing update order are not assumed behavior-preserving and need separate validation.

## 7. Repository and workflow

The canonical development repository remains:

`/home/amirabbas/Documents/Projects/BBO/beaver-behavior-optimizer-github-ready-v2/beaver-behavior-optimizer-sha256`

The university directory is not a Git repository and contains submission archives, a virtual environment and duplicate packaged files. Treat it as read-only reference material. Do not edit or overwrite the university submission when developing the fork.

All development commits belong in the canonical Git repository. Do not push or publish without explicit authorization.
