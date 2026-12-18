# Algorithm overview

The implementation exposes `bbo()` in `algorithms/bbo.py`. It accepts an objective function, problem dimension, lower and upper bounds, iteration count, population size, and an optional NumPy random generator.

The optimizer initializes candidate solutions uniformly within the search bounds, evaluates their objective values, and tracks the best-so-far candidate. During each iteration, a time-dependent phase factor controls the choice between exploration and exploitation. Candidate positions are bounded before evaluation, and an updated candidate is accepted only when it improves its objective value.

The exact update equations and operation order should be treated as part of the implementation contract. Changes to these operations require regression tests and a new experimental run.
