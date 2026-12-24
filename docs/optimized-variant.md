# Experimental optimized BBO variant

Status: experimental; not the default reference implementation

## Implementation

`algorithms/bbo_optimized.py` exposes `bbo_optimized()` with the same arguments and return structure as `bbo()`. Its only intended algorithm-neutral change is resolving the RNG integer-sampling method once before the nested loops:

- `Generator` uses `.integers`.
- `RandomState` and the legacy `np.random` module use `.randint`.

The same selected method is called at the same logical points, with the same arguments. No random values are consumed during method resolution. Update equations, random draw order, individual/coordinate processing, clipping, objective evaluation, greedy fitness updates and convergence bookkeeping are otherwise retained.

## Differential verification

The test suite compares the reference and optimized variants using:

- `numpy.random.Generator` with the same seed.
- `numpy.random.RandomState` with the same seed.
- The legacy global `np.random` module with a reset seed.
- A deterministic scripted RNG, comparing every objective input and every recorded RNG call.

Best position, best fitness and full convergence curves match exactly in all tested cases. A quick paired integration across all 23 local benchmark functions (population 12, 40 iterations, two seeds per function; 46 total runs per implementation) produced **46/46 exact matches**. The scripted test also protects the MATLAB-specific behavior where rejected candidate positions remain mutated while their old fitness values are retained.

## Initial performance result

On the i7-10750H host, Sphere D=30, N=30, 500 iterations, seven paired alternating-order runs yielded means of 2.465476 s for the reference and 1.823173 s for the optimized variant (1.352x speedup; 26.05% lower mean runtime). Exact outputs matched for all seven seeds. Full environment and per-run timings are in [performance baseline](performance-baseline.md).

## Promotion criteria

Do not replace `bbo()` or claim the optimized variant is generally faster until it is tested across the full benchmark suite, with both cheap and expensive objectives, multiple dimensions/population sizes, repeated paired runs, and unchanged solution quality. Keep output files and metadata versioned separately.
