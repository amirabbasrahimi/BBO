from __future__ import annotations

from collections.abc import Callable
import numpy as np


Objective = Callable[[np.ndarray], float]


def _bounds(lower_bound, upper_bound, dimension):
    lb = np.asarray(lower_bound, dtype=float)
    ub = np.asarray(upper_bound, dtype=float)

    if lb.ndim == 0:
        lb = np.full(dimension, float(lb))
    if ub.ndim == 0:
        ub = np.full(dimension, float(ub))

    if lb.shape != (dimension,) or ub.shape != (dimension,):
        raise ValueError("Bounds must be scalars or arrays matching dimension.")
    if np.any(lb >= ub):
        raise ValueError("Every lower bound must be smaller than its upper bound.")

    return lb, ub


def _evaluate(objective, position):
    value = float(objective(position.copy()))
    if not np.isfinite(value):
        raise ValueError("The objective function returned a non-finite value.")
    return value


def bbo(
    fitness_function: Objective,
    dimension: int,
    lower_bound,
    upper_bound,
    Max_iter: int,
    populations: int,
    *,
    rng: np.random.Generator | None = None,
):
    if not callable(fitness_function):
        raise TypeError("fitness_function must be callable.")
    if not isinstance(dimension, int) or dimension < 1:
        raise ValueError("dimension must be a positive integer.")
    if not isinstance(Max_iter, int) or Max_iter < 1:
        raise ValueError("Max_iter must be a positive integer.")
    if not isinstance(populations, int) or populations < 4:
        raise ValueError("populations must be an integer greater than or equal to 4.")

    lb, ub = _bounds(lower_bound, upper_bound, dimension)
    rng = np.random if rng is None else rng

    span = ub - lb
    population = lb + span * rng.random((dimension, populations)).T
    fitness = np.empty(populations, dtype=float)

    for i in range(populations):
        fitness[i] = _evaluate(fitness_function, population[i])

    best_index = int(np.argmin(fitness))
    best_fitness = float(fitness[best_index])
    best_solution = population[best_index].copy()
    convergence_curve = np.empty(Max_iter, dtype=float)

    for t in range(1, Max_iter + 1):
        exploration_exploitation_factor = np.sin(
            (np.pi / 2.0) * t / Max_iter
        )

        for i in range(populations):
            if rng.random() < exploration_exploitation_factor:
                for j in range(dimension):
                    k = int(rng.integers(0, populations) if hasattr(rng, "integers") else rng.randint(0, populations))
                    while k == i:
                        k = int(rng.integers(0, populations) if hasattr(rng, "integers") else rng.randint(0, populations))

                    population[i, j] = (
                        population[i, j]
                        + rng.random() * (population[k, j] - population[i, j])
                        + rng.random() * (best_solution[j] - population[i, j])
                    )
            else:
                order = np.argsort(fitness, kind="stable")
                architect_count = int(np.floor(populations * 0.25 + 0.5))
                architects = order[:architect_count]

                is_architect = bool(np.any(architects == i))

                if is_architect:
                    for j in range(dimension):
                        if rng.random() < 0.5:
                            k = int(architects[int(rng.integers(0, architect_count) if hasattr(rng, "integers") else rng.randint(0, architect_count))])
                            population[i, j] = (
                                population[i, j]
                                + rng.random() * (population[k, j] - population[i, j])
                            )
                else:
                    for j in range(dimension):
                        if rng.random() < 0.5:
                            k = int(architects[int(rng.integers(0, architect_count) if hasattr(rng, "integers") else rng.randint(0, architect_count))])
                            population[i, j] = (
                                population[i, j]
                                + rng.random() * (population[k, j] - population[i, j])
                            )
                        else:
                            disturbance = (
                                np.cos((np.pi / 2.0) * t / Max_iter)
                                * span[j]
                                * rng.normal()
                                / 10.0
                            )
                            population[i, j] = population[i, j] + disturbance

            population[i] = np.maximum(population[i], lb)
            population[i] = np.minimum(population[i], ub)

            new_fitness = _evaluate(fitness_function, population[i])
            if new_fitness < fitness[i]:
                fitness[i] = new_fitness
                if new_fitness < best_fitness:
                    best_fitness = new_fitness
                    best_solution = population[i].copy()

        convergence_curve[t - 1] = best_fitness

    return best_solution, best_fitness, convergence_curve
