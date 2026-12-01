
import argparse
import csv
import time
from pathlib import Path
from collections import defaultdict

from hybrid_timetable_ga import (
    HybridGeneticAlgorithm,
    parse_itc_course_dataset,
)


def run_experiment(
    dataset,
    population,
    generations,
    seed,
    mode,
    tabu_size,
    neighborhood_size
):
    root = Path(__file__).resolve().parents[2]

    dataset_path = (
        root / "dataset_course" / f"{dataset}.ctt"
    )

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    problem = parse_itc_course_dataset(dataset_path)

    if mode == "ga_local":
        tabu_enabled = False

    elif mode == "ga_tabu":
        tabu_enabled = True

    else:
        raise ValueError(f"Unknown mode: {mode}")

    ga = HybridGeneticAlgorithm(
        problem=problem,
        population_size=population,
        generations=generations,
        mutation_rate=0.08,
        selection="tournament",
        crossover="multi_point",
        local_search=True,
        tabu_enabled=tabu_enabled,
        tabu_size=tabu_size,
        tabu_neighborhood_size=neighborhood_size,
        adaptive=False,
        seed=seed,
    )

    start = time.perf_counter()

    best, pareto = ga.run()

    execution_time = time.perf_counter() - start

    validation = problem.validate(best)

    return {
        "dataset": dataset,
        "population": population,
        "generations": generations,
        "seed": seed,
        "algorithm": mode,
        "hard_violations": validation["hard_violations"],
        "soft_score": validation["soft_score"],
        "room_imbalance": validation["room_imbalance"],
        "feasible": validation["feasible"],
        "execution_time_seconds": round(
            execution_time, 4
        ),
        "pareto_size": len(pareto),
        "status": "success",
        "error": "",
    }


def save_results(rows, output_dir):

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    raw_file = output_dir / "ga_vs_tabu_raw.csv"

    fields = [
        "dataset",
        "population",
        "generations",
        "seed",
        "algorithm",
        "hard_violations",
        "soft_score",
        "room_imbalance",
        "feasible",
        "execution_time_seconds",
        "pareto_size",
        "status",
        "error",
    ]

    with raw_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(rows)

    groups = defaultdict(list)

    for row in rows:

        if row["status"] == "success":

            key = (
                row["dataset"],
                row["population"],
                row["algorithm"],
            )

            groups[key].append(row)

    summary_file = (
        output_dir / "ga_vs_tabu_summary.csv"
    )

    summary_fields = [
        "dataset",
        "population",
        "algorithm",
        "successful_runs",
        "feasible_runs",
        "mean_hard_violations",
        "mean_soft_score",
        "mean_room_imbalance",
        "mean_execution_time_seconds",
    ]

    with summary_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=summary_fields
        )

        writer.writeheader()

        for (
            dataset,
            population,
            algorithm
        ), runs in sorted(groups.items()):

            count = len(runs)

            writer.writerow({
                "dataset": dataset,
                "population": population,
                "algorithm": algorithm,

                "successful_runs": count,

                "feasible_runs": sum(
                    bool(r["feasible"])
                    for r in runs
                ),

                "mean_hard_violations": sum(
                    float(r["hard_violations"])
                    for r in runs
                ) / count,

                "mean_soft_score": sum(
                    float(r["soft_score"])
                    for r in runs
                ) / count,

                "mean_room_imbalance": sum(
                    float(r["room_imbalance"])
                    for r in runs
                ) / count,

                "mean_execution_time_seconds": sum(
                    float(r["execution_time_seconds"])
                    for r in runs
                ) / count,
            })

    print("\nRaw results:", raw_file)
    print("Summary:", summary_file)


def main():

    parser = argparse.ArgumentParser(
        description=(
            "GA + Local Search vs "
            "GA + Local Search + Tabu Search"
        )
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
        default=[10]
    )

    parser.add_argument(
        "--generations",
        type=int,
        default=20
    )

    parser.add_argument(
        "--seeds",
        nargs="+",
        type=int,
        default=[42, 43]
    )

    parser.add_argument(
        "--tabu-size",
        type=int,
        default=20
    )

    parser.add_argument(
        "--neighborhood-size",
        type=int,
        default=8
    )

    parser.add_argument(
        "--out",
        default="outputs/research_experiments/ga_vs_tabu"
    )

    args = parser.parse_args()

    if args.tabu_size < 1:
        parser.error("--tabu-size must be at least 1")

    if args.neighborhood_size < 1:
        parser.error("--neighborhood-size must be at least 1")

    if args.generations < 1:
        parser.error("--generations must be at least 1")

    if any(p < 4 for p in args.populations):
        parser.error("Population sizes must be at least 4")

    rows = []

    configurations = [
        (dataset, population, seed, mode)
        for dataset in args.datasets
        for population in args.populations
        for seed in args.seeds
        for mode in ["ga_local", "ga_tabu"]
    ]

    total = len(configurations)

    print(
        "Starting GA vs GA + Tabu Search experiment"
    )

    print(
        "Local search is enabled in both configurations."
    )

    print(
        "Tabu memory size:",
        args.tabu_size
    )

    print(
        "Neighbourhood size:",
        args.neighborhood_size
    )

    print("Total runs:", total)

    for number, (
        dataset,
        population,
        seed,
        mode
    ) in enumerate(configurations, start=1):

        print(
            f"\nRun {number}/{total} | "
            f"Dataset: {dataset} | "
            f"Population: {population} | "
            f"Configuration: {mode} | "
            f"Seed: {seed}"
        )

        try:

            result = run_experiment(
                dataset=dataset,
                population=population,
                generations=args.generations,
                seed=seed,
                mode=mode,
                tabu_size=args.tabu_size,
                neighborhood_size=args.neighborhood_size,
            )

            print(
                f"Hard: {result['hard_violations']} | "
                f"Soft: {result['soft_score']} | "
                f"Room imbalance: {result['room_imbalance']} | "
                f"Feasible: {result['feasible']} | "
                f"Time: {result['execution_time_seconds']} seconds"
            )

        except Exception as exc:

            result = {
                "dataset": dataset,
                "population": population,
                "generations": args.generations,
                "seed": seed,
                "algorithm": mode,
                "hard_violations": "",
                "soft_score": "",
                "room_imbalance": "",
                "feasible": False,
                "execution_time_seconds": "",
                "pareto_size": "",
                "status": "failed",
                "error": str(exc),
            }

            print("Experiment failed:", exc)

        rows.append(result)

        save_results(
            rows,
            Path(args.out)
        )

    print("\nAll experiments completed.")

    save_results(
        rows,
        Path(args.out)
    )


if __name__ == "__main__":
    main()
