# MATLAB comparison and reproducibility limits

The Python implementation is intended to follow the algorithmic update logic documented for the MATLAB implementation. However, equal seed values do not imply identical random sequences across MATLAB and NumPy. Their random number generators and sampling APIs can differ.

Therefore this project does not claim bit-for-bit numerical equivalence with MATLAB. Such a claim would require a controlled comparison of update traces and a compatible random-number stream, not merely matching parameter values.

Benchmark F7 adds a random term during objective evaluation. This makes the objective stochastic and affects run-to-run comparisons.
