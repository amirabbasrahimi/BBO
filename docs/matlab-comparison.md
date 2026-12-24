# MATLAB comparison and reproducibility limits

The reference Python implementation is a source-structure port of the released MATLAB `BBO.m` files. The university reference directory and the active fork contain byte-identical `algorithms/bbo.py` files. The exact behaviors to preserve are documented in [MATLAB-aligned baseline](matlab-aligned-baseline.md). However, equal seed values do not imply identical random sequences across MATLAB and NumPy. Their random number generators and sampling APIs can differ.

Therefore this project does not claim bit-for-bit numerical equivalence with MATLAB. Such a claim would require a controlled comparison of update traces and a compatible random-number stream, not merely matching parameter values.

Benchmark F7 adds a random term during objective evaluation. This makes the objective stochastic and affects run-to-run comparisons.

## Paper equations versus the released MATLAB source

A separate source-level review found that the released `BBO.m` implementation and the paper's description are not fully identical:

- The paper describes drawing one phase-selection value `r1` at each iteration to choose the phase for the population. The released MATLAB code draws `rand` inside the loop over individuals, so phase selection is per individual.
- The paper's Eq. (5) presents the prospector's architect-learning term and Gaussian disturbance term in the same update expression. The released MATLAB code implements these as mutually exclusive `if/else` branches (learning or disturbance).

The Python optimizer preserves the released MATLAB source's control flow. The project has selected MATLAB-source compatibility as the reference baseline. This does not claim that the released source exactly implements every equation and pseudocode statement in the paper. Any paper-faithful variant must be developed and named separately; it must not replace the MATLAB-aligned baseline silently.

The original paper evaluates CEC 2017 (30 functions, dimensions 30/50/100) and CEC 2022 (12 functions, dimensions 10/20). The local F1–F23 suite is a separate classical benchmark collection and is not a reproduction of those experiments.
