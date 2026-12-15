import os
import numpy as np
import matplotlib.pyplot as plt

from functions import levy_n13, LEVY_BOUNDS
from simulated_annealing import simulated_annealing
from tabu_search import tabu_search
from optimizer import optimize


def run_algorithms():
    """Запуск трёх алгоритмов с одинаковым seed."""

    algorithms = {
        "Simulated Annealing": simulated_annealing,
        "Tabu Search": tabu_search,
        "Hybrid SA + Tabu": optimize
    }

    results = {}

    for name, algorithm in algorithms.items():
        print(f"Запуск: {name}")

        result = algorithm(
            levy_n13,
            LEVY_BOUNDS,
            max_nfe=10000,
            seed=42
        )

        results[name] = result

        print(f"  Найденное значение: {result['f']:.10f}")
        print(f"  NFE: {result['nfe']}")
        print(f"  History: {len(result['history'])}")
        print(f"  Snapshots: {result['snapshots'].shape}")

    return results

def plot_convergence(results):
    """Построение графика сходимости."""

    plt.figure(figsize=(11, 6))

    for name, result in results.items():
        history = result["history"]

        plt.semilogy(
            np.arange(1, len(history) + 1),
            np.maximum(history, 1e-12),
            label=name
        )

        if name == "Hybrid SA + Tabu" and "switches" in result:
            for sw in result["switches"]:
                plt.axvline(
                    sw["nfe"],
                    linestyle="--",
                    alpha=0.25,
                    color="gray",
                    linewidth=0.8
                )

    plt.xlabel("Количество вычислений функции (NFE)")
    plt.ylabel("Лучшее значение целевой функции")
    plt.title("Сходимость алгоритмов оптимизации")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig("img/convergence.png", dpi=300)
    plt.close()

    print("Сохранён график сходимости.")


def create_contour():
    """Создание контурной карты функции Levy N.13."""

    x1 = np.linspace(-10, 10, 250)
    x2 = np.linspace(-10, 10, 250)

    X1, X2 = np.meshgrid(x1, x2)

    Z = np.zeros_like(X1)

    for i in range(X1.shape[0]):
        for j in range(X1.shape[1]):
            Z[i, j] = levy_n13(
                np.array([X1[i, j], X2[i, j]])
            )

    return X1, X2, Z


def plot_trajectory(name, result, X1, X2, Z, filename):
    """Построение траектории поиска одного алгоритма."""

    snapshots = result["snapshots"]

    plt.figure(figsize=(9, 7))

    plt.contourf(
        X1,
        X2,
        Z,
        levels=40
    )

    plt.colorbar(label="Значение функции")

    plt.contour(
        X1,
        X2,
        Z,
        levels=20,
        colors="black",
        alpha=0.25,
        linewidths=0.5
    )

    # Отображаем каждую 25-ю исследованную точку.
    points = snapshots[::25]

    plt.scatter(
        points[:, 0],
        points[:, 1],
        s=8,
        alpha=0.5,
        label="Исследованные точки"
    )

    # Начальная точка.
    plt.scatter(
        snapshots[0, 0],
        snapshots[0, 1],
        marker="s",
        s=80,
        label="Начальная точка"
    )

    # Лучшее найденное решение.
    best_x = result["x"]

    plt.scatter(
        best_x[0],
        best_x[1],
        marker="*",
        s=180,
        label="Лучшее решение"
    )

    # Известный глобальный минимум.
    plt.scatter(
        1,
        1,
        marker="X",
        s=100,
        label="Глобальный минимум (1, 1)"
    )

    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.title(f"Траектория поиска: {name}")
    plt.legend()
    plt.tight_layout()

    plt.savefig(filename, dpi=300)
    plt.close()

    print(f"Сохранён график: {filename}")


def main():
    os.makedirs("img", exist_ok=True)

    results = run_algorithms()

    plot_convergence(results)

    X1, X2, Z = create_contour()

    plot_trajectory(
        "Simulated Annealing",
        results["Simulated Annealing"],
        X1, X2, Z,
        "img/trajectory_sa.png"
    )

    plot_trajectory(
        "Tabu Search",
        results["Tabu Search"],
        X1, X2, Z,
        "img/trajectory_tabu.png"
    )

    plot_trajectory(
        "Hybrid SA + Tabu",
        results["Hybrid SA + Tabu"],
        X1, X2, Z,
        "img/trajectory_hybrid.png"
    )

    print("\nВсе графики успешно построены!")


if __name__ == "__main__":
    main()