# Benchmark suite: scientific validation

Validation date: 2026-12-24

## Scope and interpretation

This repository contains 23 classical benchmark functions. It is not the benchmark suite used in the original Beaver Behavior Optimizer (BBO) paper. The paper reports CEC 2017 F1-F30 at dimensions 30/50/100 and CEC 2022 F1-F12 at dimensions 10/20. Therefore the local F1-F23 results cannot be compared directly with the paper's CEC tables or described as a reproduction of those experiments.

The local suite is a conventional mixed collection: F1-F13 are scalable classical numerical test functions; F14-F23 are fixed-dimensional global-optimization problems. Function numbering is local to this repository and must not be confused with CEC function numbering.

## Function inventory

| ID | Function | Dimension | Search domain | Reference minimum |
|---|---|---:|---|---:|
| F1 | Sphere | 30 | [-100,100]^30 | 0 |
| F2 | Schwefel 2.22 | 30 | [-10,10]^30 | 0 |
| F3 | Schwefel 1.2 | 30 | [-100,100]^30 | 0 |
| F4 | Schwefel 2.21 (max-absolute) | 30 | [-100,100]^30 | 0 |
| F5 | Rosenbrock | 30 | [-30,30]^30 | 0 |
| F6 | Step | 30 | [-100,100]^30 | 0 |
| F7 | Quartic with uniform random noise | 30 | [-1.28,1.28]^30 | Infimum 0; each evaluation adds U[0,1) |
| F8 | Schwefel 2.26 | 30 | [-500,500]^30 | approximately -12569.4866 |
| F9 | Rastrigin | 30 | [-5.12,5.12]^30 | 0 |
| F10 | Ackley | 30 | [-32.768,32.768]^30 | 0 |
| F11 | Griewank | 30 | [-600,600]^30 | 0 |
| F12 | Generalized Penalized 1 | 30 | [-50,50]^30 | 0 |
| F13 | Generalized Penalized 2 | 30 | [-50,50]^30 | 0 |
| F14 | Shekel's Foxholes / De Jong F5 | 2 | [-65.536,65.536]^2 | approximately 0.9980038388 |
| F15 | Kowalik | 4 | [-5,5]^4 | approximately 0.00030749525 |
| F16 | Six-Hump Camel | 2 | [-3,3] x [-2,2] | approximately -1.0316284535 |
| F17 | Branin-Hoo | 2 | [-5,10] x [0,15] | approximately 0.3978873577 |
| F18 | Goldstein-Price | 2 | [-2,2]^2 | 3 |
| F19 | Hartmann 3 | 3 | [0,1]^3 | approximately -3.8627821478 |
| F20 | Hartmann 6 | 6 | [0,1]^6 | approximately -3.3223680114 |
| F21 | Shekel 5 | 4 | [0,10]^4 | approximately -10.1531958510 |
| F22 | Shekel 7 | 4 | [0,10]^4 | approximately -10.4028188369 |
| F23 | Shekel 10 | 4 | [0,10]^4 | approximately -10.5362837262 |

## Corrections made

1. F16 bounds were corrected from the overly broad square [-5,5]^2 to the standard rectangle x1 in [-3,3], x2 in [-2,2].
2. F17 bounds were corrected from a single shared scalar interval to the standard coordinate-specific rectangle x1 in [-5,10], x2 in [0,15]. The optimizer already supported vector bounds; no optimizer rewrite was needed.
3. F20 (Hartmann 6) contained a coefficient typo in P: the second coordinate of row 3 was 0.1415 instead of 0.1451. The corrected published coefficient returns -3.3223680114155 at the known global minimizer.

## Revalidation

The affected functions F16, F17 and F20 were each rerun for 30 independent runs using population 30, 500 iterations, base seed 42 and the existing per-function seed schedule `42 + function_index * 1000 + run_index` (zero-based run index). Thus 90 runs were recomputed. Their raw records, summary rows and convergence plots were replaced. Other function records were retained from the 2026-12-19 experiment because their formulas and domains were unchanged.

- F16: all 30 runs reached the known global minimum within numerical tolerance.
- F17: all 30 runs reached the known global minimum within numerical tolerance.
- F20: 24/30 runs reached the global basin; 6/30 converged to a secondary local basin near -3.2031619. The corrected reference point evaluates to -3.3223680114155.
- The raw file contains 690 records (30 per function), the summary has 23 rows, and 23 convergence plots are present.

F7 is intrinsically noisy: the objective adds a fresh uniform random value on each call. Its result statistics are therefore not deterministic properties of the underlying quartic term alone. The runner seeds NumPy's global random state for each run, but reproducibility across NumPy versions or other RNG implementations is not guaranteed.

## Algorithm specification: MATLAB source versus paper

The Python implementation follows the released MATLAB `BBO.m` control flow. A source comparison with the paper identifies two specification differences that must not be silently conflated:

- Paper text describes one phase decision per iteration for the population; MATLAB code makes the decision inside the individual loop.
- Paper Eq. (5) shows a gated architect-learning term and a Gaussian disturbance term in one update expression; MATLAB source uses mutually exclusive learning-versus-disturbance branches.

No optimizer behavior was changed in this validation pass. A decision is still required on whether the project prioritizes (A) compatibility with the released MATLAB source, or (B) a paper-equation-faithful implementation. Those variants may produce different results.

## References

- Ouyang et al., “Beaver behavior optimizer: A novel metaheuristic algorithm for solar PV parameter identification and engineering problems,” *Journal of Advanced Research* 84 (2026), 525-555. DOI: https://doi.org/10.1016/j.jare.2025.09.001. The paper's benchmark section describes CEC 2017 F1-F30 and CEC 2022 F1-F12.
- Yao, X., Liu, Y., and Lin, G., “Evolutionary programming made faster,” *IEEE Transactions on Evolutionary Computation* 3(2), 82-102 (1999). DOI: https://doi.org/10.1109/4235.771163. Reference family for the scalable F1-F13 classical functions.
- Jamil, M. and Yang, X.-S., “A Literature Survey of Benchmark Functions for Global Optimization Problems,” *International Journal of Mathematical Modelling and Numerical Optimisation* 4(2), 150-194 (2013). DOI: https://doi.org/10.1504/IJMMNO.2013.055204.
- Dixon, L. C. W. and Szegö, G. P. (eds.), *Towards Global Optimization* (1978), a foundational source for fixed-dimensional global optimization test problems.
- Surjanovic, S. and Bingham, D., Virtual Library of Simulation Experiments: Test Functions, including Branin and Six-Hump Camel reference domains: https://www.sfu.ca/~ssurjano/.

## Limitations

This is a formula/domain/reference-point audit, not a proof of every mathematical property or a full independent reimplementation of all 23 functions. The current unit tests check known reference points and critical domains. CEC benchmark implementations, source licensing, and an independent MATLAB runtime comparison remain separate tasks.
