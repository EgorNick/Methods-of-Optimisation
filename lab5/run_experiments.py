
import csv
import time
import numpy as np

from functions import levy_n13, LEVY_BOUNDS
from simulated_annealing import simulated_annealing
from tabu_search import tabu_search
from optimizer import optimize


RUNS = 30
MAX_NFE = 10000

ALGORITHMS = {
    "Simulated Annealing": simulated_annealing,
    "Tabu Search": tabu_search,
    "Hybrid SA + Tabu": optimize
}


def run_experiments():
    all_results = {}

    for name, algorithm in ALGORITHMS.items():
        print(f"\n{'=' * 55}")
        print(f"АЛГОРИТМ: {name}")
        print(f"{'=' * 55}")

        results = []

        for run in range(RUNS):
            seed = 42 + run

            start_time = time.perf_counter()

            result = algorithm(
                f=levy_n13,
                bounds=LEVY_BOUNDS,
                max_nfe=MAX_NFE,
                seed=seed
            )

            elapsed = time.perf_counter() - start_time

            record = {
                "run": run + 1,
                "seed": seed,
                "x1": result["x"][0],
                "x2": result["x"][1],
                "f": result["f"],
                "nfe": result["nfe"],
                "time": elapsed
            }

            results.append(record)

            print(
                f"Запуск {run + 1:02d}/{RUNS}: "
                f"f={result['f']:.8f}, "
                f"NFE={result['nfe']}, "
                f"time={elapsed:.4f} s"
            )

        all_results[name] = results

        values = np.array([r["f"] for r in results])
        times = np.array([r["time"] for r in results])

        print("\nСтатистика:")
        print(f"Лучший результат: {np.min(values):.10f}")
        print(f"Среднее:          {np.mean(values):.10f}")
        print(f"Медиана:          {np.median(values):.10f}")
        print(f"Худший результат: {np.max(values):.10f}")
        print(f"Стандартное отклонение: {np.std(values):.10f}")
        print(f"Среднее время:    {np.mean(times):.4f} s")

    # Сохранение результатов
    with open(
        "results/experiment_results.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        fieldnames = [
            "algorithm",
            "run",
            "seed",
            "x1",
            "x2",
            "f",
            "nfe",
            "time"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for name, results in all_results.items():
            for record in results:
                writer.writerow({
                    "algorithm": name,
                    **record
                })

    print("\nРезультаты сохранены в:")
    print("results/experiment_results.csv")


if __name__ == "__main__":
    run_experiments()
