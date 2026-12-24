#!/usr/bin/env python3
"""Paired, reproducible comparison of MATLAB-aligned and optimized BBO."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import platform
from pathlib import Path
import subprocess
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from algorithms import bbo, bbo_optimized
from benchmarks import get_benchmark


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def stats(values: list[float]) -> dict[str, float]:
    arr = np.asarray(values, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "best": float(np.min(arr)),
        "worst": float(np.max(arr)),
    }


def load_existing(path: Path) -> dict[tuple[str, int], dict[str, str]]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return {(row["function"], int(row["run"])): row for row in rows}


def write_summary(raw_rows: list[dict[str, str]], output_dir: Path) -> list[dict[str, object]]:
    summary: list[dict[str, object]] = []
    for index in range(1, 24):
        name = f"F{index}"
        rows = [r for r in raw_rows if r["function"] == name]
        if not rows:
            continue
        ref = [float(r["reference_best_fitness"]) for r in rows]
        opt = [float(r["optimized_best_fitness"]) for r in rows]
        ref_time = [float(r["reference_runtime_seconds"]) for r in rows]
        opt_time = [float(r["optimized_runtime_seconds"]) for r in rows]
        delta = np.asarray(opt, dtype=float) - np.asarray(ref, dtype=float)
        exact = sum(r["exact_match"] == "True" for r in rows)
        rs, os_ = stats(ref), stats(opt)
        rt, ot = stats(ref_time), stats(opt_time)
        summary.append({
            "function": name,
            "runs_completed": len(rows),
            "reference_mean": rs["mean"], "reference_median": rs["median"],
            "reference_std": rs["std"], "reference_best": rs["best"],
            "reference_worst": rs["worst"],
            "optimized_mean": os_["mean"], "optimized_median": os_["median"],
            "optimized_std": os_["std"], "optimized_best": os_["best"],
            "optimized_worst": os_["worst"],
            "paired_delta_mean_optimized_minus_reference": float(np.mean(delta)),
            "paired_delta_std": float(np.std(delta, ddof=1)) if len(delta) > 1 else 0.0,
            "exact_output_matches": exact,
            "exact_match_rate": exact / len(rows),
            "reference_runtime_mean_seconds": rt["mean"],
            "optimized_runtime_mean_seconds": ot["mean"],
            "runtime_speedup_ratio": rt["mean"] / ot["mean"] if ot["mean"] else float("inf"),
            "runtime_reduction_percent": (1.0 - ot["mean"] / rt["mean"]) * 100 if rt["mean"] else 0.0,
        })

    if summary:
        with (output_dir / "summary_by_function.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(summary[0]))
            writer.writeheader()
            writer.writerows(summary)

        labels = [r["function"] for r in summary]
        ref = [float(r["reference_runtime_mean_seconds"]) for r in summary]
        opt = [float(r["optimized_runtime_mean_seconds"]) for r in summary]
        x = np.arange(len(labels))
        width = 0.38
        fig, ax = plt.subplots(figsize=(14, 6))
        ax.bar(x - width / 2, ref, width, label="MATLAB-aligned reference")
        ax.bar(x + width / 2, opt, width, label="Optimized")
        ax.set_ylabel("Mean runtime per run (seconds)")
        ax.set_title("BBO reference vs optimized runtime by benchmark")
        ax.set_xticks(x, labels, rotation=45)
        ax.legend()
        ax.grid(axis="y", alpha=0.25)
        fig.tight_layout()
        fig.savefig(output_dir / "runtime_by_function.png", dpi=160)
        plt.close(fig)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=30)
    parser.add_argument("--population", type=int, default=30)
    parser.add_argument("--iterations", type=int, default=500)
    parser.add_argument("--base-seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=Path("results/optimized-comparison/full-2026-12-25"))
    args = parser.parse_args()
    if args.runs < 1 or args.population < 4 or args.iterations < 1:
        parser.error("runs >= 1, population >= 4 and iterations >= 1 are required")

    root = Path(__file__).resolve().parents[1]
    output_dir = args.output_dir if args.output_dir.is_absolute() else root / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_path = output_dir / "raw_paired_runs.csv"
    existing = load_existing(raw_path)
    expected = args.runs * 23
    if len(existing) > expected:
        raise SystemExit("Existing raw CSV contains more runs than the requested configuration.")

    try:
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    except Exception:
        commit = "unknown"

    metadata_path = output_dir / "experiment_metadata.json"
    configuration = {
        "benchmark_suite": "local_classical_F1-F23",
        "runs_per_function": args.runs,
        "population": args.population,
        "iterations": args.iterations,
        "base_seed": args.base_seed,
        "seed_schedule": "base_seed + function_index*1000 + run_index_zero_based",
        "rng": "NumPy legacy global np.random; reset to same seed before each implementation",
        "pairing": "reference and optimized run with identical seeds; execution order alternates by run index",
        "exact_match_definition": "best position, best fitness and complete convergence curve are exactly equal",
    }
    if metadata_path.exists():
        previous = json.loads(metadata_path.read_text(encoding="utf-8"))
        if previous.get("configuration") != configuration:
            raise SystemExit("Existing metadata configuration differs; choose a new output directory.")
    else:
        metadata_path.write_text(json.dumps({
            "status": "running",
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit,
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "platform": platform.platform(),
            "configuration": configuration,
            "completed_pairs": len(existing),
            "expected_pairs": expected,
        }, indent=2) + "\n", encoding="utf-8")

    columns = [
        "function", "run", "seed", "reference_best_fitness", "optimized_best_fitness",
        "absolute_fitness_delta", "exact_match", "reference_runtime_seconds",
        "optimized_runtime_seconds",
    ]
    mode = "a" if raw_path.exists() else "w"
    with raw_path.open(mode, newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        if mode == "w":
            writer.writeheader()
            handle.flush()
        completed = len(existing)
        for function_index in range(1, 24):
            name = f"F{function_index}"
            objective, lower, upper, dimension = get_benchmark(name)
            function_completed = 0
            for run_index in range(args.runs):
                key = (name, run_index + 1)
                if key in existing:
                    function_completed += 1
                    continue
                seed = args.base_seed + function_index * 1000 + run_index
                if run_index % 2 == 0:
                    np.random.seed(seed)
                    start = time.perf_counter()
                    reference = bbo(objective, dimension, lower, upper, args.iterations, args.population, rng=np.random)
                    ref_time = time.perf_counter() - start
                    np.random.seed(seed)
                    start = time.perf_counter()
                    optimized = bbo_optimized(objective, dimension, lower, upper, args.iterations, args.population, rng=np.random)
                    opt_time = time.perf_counter() - start
                else:
                    np.random.seed(seed)
                    start = time.perf_counter()
                    optimized = bbo_optimized(objective, dimension, lower, upper, args.iterations, args.population, rng=np.random)
                    opt_time = time.perf_counter() - start
                    np.random.seed(seed)
                    start = time.perf_counter()
                    reference = bbo(objective, dimension, lower, upper, args.iterations, args.population, rng=np.random)
                    ref_time = time.perf_counter() - start

                same_position = np.array_equal(reference[0], optimized[0])
                same_fitness = reference[1] == optimized[1]
                same_curve = np.array_equal(reference[2], optimized[2])
                exact = same_position and same_fitness and same_curve
                row = {
                    "function": name, "run": run_index + 1, "seed": seed,
                    "reference_best_fitness": repr(float(reference[1])),
                    "optimized_best_fitness": repr(float(optimized[1])),
                    "absolute_fitness_delta": repr(abs(float(optimized[1]) - float(reference[1]))),
                    "exact_match": exact,
                    "reference_runtime_seconds": f"{ref_time:.9f}",
                    "optimized_runtime_seconds": f"{opt_time:.9f}",
                }
                writer.writerow(row)
                handle.flush()
                existing[key] = {k: str(v) for k, v in row.items()}
                completed += 1
                function_completed += 1
                print(f"[{completed}/{expected}] {name} run {run_index + 1}/{args.runs}: exact={exact} ref={ref_time:.3f}s opt={opt_time:.3f}s", flush=True)
                if not exact:
                    print(f"MISMATCH {name} run {run_index + 1}: ref={reference[1]} opt={optimized[1]}", flush=True)
            print(f"--- {name}: {function_completed}/{args.runs} runs available ---", flush=True)

    raw_rows = list(existing.values())
    summary = write_summary(raw_rows, output_dir)
    all_exact = sum(r["exact_match"] == "True" for r in raw_rows)
    ref_times = [float(r["reference_runtime_seconds"]) for r in raw_rows]
    opt_times = [float(r["optimized_runtime_seconds"]) for r in raw_rows]
    metadata = {
        "status": "completed" if len(raw_rows) == expected and all_exact == expected else "incomplete_or_mismatch",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": commit,
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "platform": platform.platform(),
        "configuration": configuration,
        "completed_pairs": len(raw_rows),
        "expected_pairs": expected,
        "exact_output_matches": all_exact,
        "exact_match_rate": all_exact / len(raw_rows) if raw_rows else 0.0,
        "reference_total_runtime_seconds": sum(ref_times),
        "optimized_total_runtime_seconds": sum(opt_times),
        "aggregate_speedup_ratio": sum(ref_times) / sum(opt_times) if sum(opt_times) else None,
        "aggregate_runtime_reduction_percent": (1 - sum(opt_times) / sum(ref_times)) * 100 if sum(ref_times) else None,
        "source_sha256": {
            "algorithms/bbo.py": sha256(root / "algorithms/bbo.py"),
            "algorithms/bbo_optimized.py": sha256(root / "algorithms/bbo_optimized.py"),
        },
        "outputs": ["raw_paired_runs.csv", "summary_by_function.csv", "runtime_by_function.png"],
    }
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print("\n=== FINAL SUMMARY ===", flush=True)
    print(json.dumps({k: metadata[k] for k in ["completed_pairs", "expected_pairs", "exact_output_matches", "exact_match_rate", "aggregate_speedup_ratio", "aggregate_runtime_reduction_percent"]}, indent=2), flush=True)
    if len(raw_rows) != expected or all_exact != expected:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
