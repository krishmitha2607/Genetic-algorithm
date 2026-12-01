
"""
Automated experiments for ITC-2007 course timetabling.

Experiments:
1. Population size comparison
2. Fixed vs adaptive mutation
3. Execution time measurement
4. Multiple course benchmark datasets
5. Repeated trials with different random seeds

Outputs:
- Raw experiment results CSV
- Aggregated experiment summary CSV
"""

import argparse
import csv
import time
from pathlib import Path
from collections import defaultdict
from statistics import mean

from hybrid_timetable_ga import (
    HybridGeneticAlgorithm,
    parse_itc_course_dataset
)


def run_single_experiment(
    dataset,
    population,
    generations,
    adaptive,
    seed,
    local_search=True
):
    """Run one GA configuration and return its measurements."""

    root = Path(__file__).resolve().parents[2]
    dataset_path = root / "dataset_course" / f"{dataset}.ctt"

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    problem = parse_itc_course_dataset(dataset_path)

    ga = HybridGeneticAlgorithm(
        problem,
        population_size=population,
        generations=generations,
        adaptive=adaptive,
        seed=seed,
        local_search=local_search
    )

    start_time = time.perf_counter()

    best, pareto = ga.run()

    execution_time = time.perf_counter() - start_time

    validation = problem.validate(best)

    return {
        "hard_violations": validation["hard_violations"],
        "soft_score": validation["soft_score"],
        "room_imbalance": validation["room_imbalance"],
        "feasible": validation["feasible"],
        "execution_time_seconds": round(execution_time, 4)
    }


def save_raw_results(rows, output_path):
    """Save individual experiment results."""

    fields = [
        "dataset",
        "population",
        "generations",
        "mutation_mode",
        "seed",
        "hard_violations",
        "soft_score",
        "room_imbalance",
        "feasible",
        "execution_time_seconds",
        "status",
        "error"
    ]

    with output_path.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(rows)


def save_summary(rows, output_path):
    """Calculate average performance for each configuration."""

    grouped = defaultdict(list)

    for row in rows:
        if row["status"] == "success":
            key = (
                row["dataset"],
                row["population"],
                row["mutation_mode"]
            )
            grouped[key].append(row)

    fields = [
        "dataset",
        "population",
        "mutation_mode",
        "successful_runs",
        "feasible_runs",
        "mean_hard_violations",
        "mean_soft_score",
        "mean_room_imbalance",
        "mean_execution_time_seconds"
    ]

    with output_path.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()

        for (dataset, population, mode), results in sorted(
            grouped.items()
        ):

            writer.writerow({
                "dataset": dataset,
                "population": population,
                "mutation_mode": mode,
                "successful_runs": len(results),
                "feasible_runs": sum(
                    1 for r in results
                    if r["feasible"]
                ),
                "mean_hard_violations": round(
                    mean(r["hard_violations"] for r in results), 4
                ),
                "mean_soft_score": round(
                    mean(r["soft_score"] for r in results), 4
                ),
                "mean_room_imbalance": round(
                    mean(r["room_imbalance"] for r in results), 4
                ),
                "mean_execution_time_seconds": round(
                    mean(
                        r["execution_time_seconds"]
                        for r in results
                    ), 4
                )
            })


def main():

    parser = argparse.ArgumentParser(
        description="Automated ITC course timetabling experiments"
    )

    parser.add_argument(
        "--datasets",
        nargs="+",
        default=["comp01", "comp02"]
    )

    parser.add_argument(
        "--populations",
        nargs="+",
        type=int,
        default=[5, 10]
    )

    parser.add_argument(
        "--generations",
        type=int,
        default=10
    )

    parser.add_argument(
        "--seeds",
        nargs="+",
        type=int,
        default=[42, 43]
    )

    parser.add_argument(
        "--out",
        default="outputs/course_experiments"
    )

    parser.add_argument(
        "--no-local-search",
        action="store_true"
    )

    args = parser.parse_args()

    output_dir = Path(args.out)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_path = output_dir / "experiment_results.csv"
    summary_path = output_dir / "experiment_summary.csv"

    rows = []

    total_runs = (
        len(args.datasets)
        * len(args.populations)
        * 2
        * len(args.seeds)
    )

    current_run = 0

    print("Starting course timetabling experiments")
    print("Total configurations:", total_runs)

    for dataset in args.datasets:

        for population in args.populations:

            for adaptive in [False, True]:

                mutation_mode = (
                    "adaptive" if adaptive else "fixed"
                )

                for seed in args.seeds:

                    current_run += 1

                    print(
                        f"\nRun {current_run}/{total_runs}"
                        f" | Dataset: {dataset}"
                        f" | Population: {population}"
                        f" | Mutation: {mutation_mode}"
                        f" | Seed: {seed}"
                    )

                    try:

                        result = run_single_experiment(
                            dataset=dataset,
                            population=population,
                            generations=args.generations,
                            adaptive=adaptive,
                            seed=seed,
                            local_search=not args.no_local_search
                        )

                        row = {
                            "dataset": dataset,
                            "population": population,
                            "generations": args.generations,
                            "mutation_mode": mutation_mode,
                            "seed": seed,
                            **result,
                            "status": "success",
                            "error": ""
                        }

                        print(
                            "Hard:", result["hard_violations"],
                            "| Soft:", result["soft_score"],
                            "| Feasible:", result["feasible"],
                            "| Time:",
                            result["execution_time_seconds"], "seconds"
                        )

                    except Exception as exc:

                        row = {
                            "dataset": dataset,
                            "population": population,
                            "generations": args.generations,
                            "mutation_mode": mutation_mode,
                            "seed": seed,
                            "hard_violations": "",
                            "soft_score": "",
                            "room_imbalance": "",
                            "feasible": "",
                            "execution_time_seconds": "",
                            "status": "failed",
                            "error": str(exc)
                        }

                        print("Experiment failed:", exc)

                    rows.append(row)

                    # Save after every run so partial results are preserved.
                    save_raw_results(rows, raw_path)

    save_summary(rows, summary_path)

    print("\nAll experiments completed.")
    print("Raw results:", raw_path)
    print("Summary:", summary_path)


if __name__ == "__main__":
    main()

