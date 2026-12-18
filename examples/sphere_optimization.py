import numpy as np
from algorithms.bbo import bbo

def sphere(x):
    return float(np.sum(np.asarray(x) ** 2))

if __name__ == "__main__":
    rng = np.random.default_rng(42)
    best_position, best_score, curve = bbo(
        sphere, dimension=10, lower_bound=-5.12, upper_bound=5.12,
        Max_iter=200, populations=30, rng=rng
    )
    print(f"Best score: {best_score:.8g}")
