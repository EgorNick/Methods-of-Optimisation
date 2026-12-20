import json
from pathlib import Path

import matplotlib.pyplot as plt


def load_results():
    """Загружает результаты оптимизации из JSON-файла."""
    results_path = Path(__file__).parent / "results.json"

    with open(results_path, "r", encoding="utf-8") as file:
        return json.load(file)


def plot_costs():
    """Строит диаграмму составляющих годовых затрат."""
    results = load_results()
    optimization = results["optimization_results"]

    labels = [
        "Оформление заказов",
        "Хранение",
        "Дефицит"
    ]

    values = [
        optimization["order_cost"],
        optimization["holding_cost"],
        optimization["shortage_cost"]
    ]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(labels, values)

    plt.title("Структура годовых затрат")
    plt.ylabel("Затраты, руб.")
    plt.xlabel("Виды затрат")
    plt.grid(axis="y", alpha=0.3)

    for bar, value in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.2f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    output_path = Path(__file__).parent / "costs_chart.png"
    plt.savefig(output_path, dpi=150)
    plt.show()

    print(f"Диаграмма сохранена: {output_path.name}")


def plot_sensitivity():
    """Строит графики зависимости результатов от бюджета."""

    budgets = [400000, 500000, 600000, 700000, 800000]
    quantities = [800, 1000, 1200, 1387, 1387]
    total_costs = [33546.75, 30740.40, 29536.17, 29246.15, 29246.15]

    figure, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].plot(budgets, quantities, marker="o")
    axes[0].set_title("Оптимальный размер заказа")
    axes[0].set_xlabel("Бюджет, руб.")
    axes[0].set_ylabel("Размер заказа, шт.")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(budgets, total_costs, marker="o")
    axes[1].set_title("Общие годовые затраты")
    axes[1].set_xlabel("Бюджет, руб.")
    axes[1].set_ylabel("Затраты, руб.")
    axes[1].grid(True, alpha=0.3)

    figure.tight_layout()

    output_path = Path(__file__).parent / "sensitivity_chart.png"
    figure.savefig(output_path, dpi=150)
    plt.show()

    print(f"График сохранён: {output_path.name}")


if __name__ == "__main__":
    plot_costs()
    plot_sensitivity()