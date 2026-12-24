from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path
import numpy as np

from algorithms import bbo
from benchmarks import get_benchmark


def run_experiments(
    output_dir="results",
    population=30,
    iterations=500,
    runs=30,
    seed=42,
    quick=False,
):
    if quick:
        population = 12
        iterations = 40
        runs = 2

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    (output_path / "plots").mkdir(exist_ok=True)

    raw_rows = []
    summary_rows = []
    convergence_by_function = {}
    total_start = time.perf_counter()

    for function_index in range(1, 24):
        name = f"F{function_index}"
        objective, lower, upper, dimension = get_benchmark(name)
        run_scores = []
        run_curves = []

        for run_index in range(runs):
            run_seed = seed + function_index * 1000 + run_index
            np.random.seed(run_seed)
            start = time.perf_counter()
            best_position, best_score, curve = bbo(
                objective,
                dimension,
                lower,
                upper,
                iterations,
                population,
                rng=np.random,
            )
            elapsed = time.perf_counter() - start

            run_scores.append(best_score)
            run_curves.append(curve)
            raw_rows.append({
                "function": name,
                "run": run_index + 1,
                "dimension": dimension,
                "best_fitness": best_score,
                "elapsed_seconds": elapsed,
                "best_position": np.array2string(best_position, precision=8, separator=","),
            })

        run_scores = np.asarray(run_scores, dtype=float)
        convergence_by_function[name] = np.mean(np.vstack(run_curves), axis=0)

        summary_rows.append({
            "function": name,
            "dimension": dimension,
            "runs": runs,
            "best": float(np.min(run_scores)),
            "mean": float(np.mean(run_scores)),
            "median": float(np.median(run_scores)),
            "std": float(np.std(run_scores, ddof=1)) if runs > 1 else 0.0,
            "worst": float(np.max(run_scores)),
        })
        print(
            f"{name}: best={np.min(run_scores):.8g}, "
            f"mean={np.mean(run_scores):.8g}, std={np.std(run_scores, ddof=1) if runs > 1 else 0.0:.5g}"
        )

    with (output_path / "raw_runs.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(raw_rows[0].keys()))
        writer.writeheader()
        writer.writerows(raw_rows)

    with (output_path / "summary_by_function.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    metadata = {
        "algorithm": "Beaver Behavior Optimizer (BBO)",
        "population": population,
        "iterations": iterations,
        "independent_runs": runs,
        "base_seed": seed,
        "objective_direction": "minimize",
        "benchmark_source": "benchmarks/benchmark_functions.py:get_benchmark",
        "benchmark_suite": "classical_23_function_collection",
        "benchmark_suite_scope_note": "This local F1-F23 collection is not the CEC 2017 F1-F30 or CEC 2022 F1-F12 suites used in the original BBO paper.",
        "benchmark_provenance": "authored_by_project_maintainer_with_ai_assistance",
        "benchmark_license_status": "covered_by_repository_root_MIT_license",
        "functions": [f"F{i}" for i in range(1, 24)],
        "note": "F7 includes a random additive term at each objective evaluation.",
        "elapsed_total_seconds": time.perf_counter() - total_start,
    }
    (output_path / "experiment_metadata.json").write_text(
        __import__("json").dumps(metadata, indent=2), encoding="utf-8"
    )

    try:
        import matplotlib.pyplot as plt

        for name, curve in convergence_by_function.items():
            plt.figure(figsize=(8, 5))
            plt.plot(np.arange(len(curve)), curve)
            plt.xlabel("Iteration")
            plt.ylabel("Best fitness")
            plt.title(f"BBO convergence - {name}")
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig(output_path / "plots" / f"convergence_{name}.png", dpi=150)
            plt.close()
    except ImportError:
        print("Matplotlib is not installed; convergence plots were skipped.")

    print(f"\nCompleted in {metadata['elapsed_total_seconds']:.2f} seconds.")
    return summary_rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--population", type=int, default=30)
    parser.add_argument("--iterations", type=int, default=500)
    parser.add_argument("--runs", type=int, default=30)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default="results")
    args = parser.parse_args()

    run_experiments(
        output_dir=args.output,
        population=args.population,
        iterations=args.iterations,
        runs=args.runs,
        seed=args.seed,
        quick=args.quick,
    )
