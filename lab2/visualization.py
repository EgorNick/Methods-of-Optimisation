
import numpy as np
import matplotlib.pyplot as plt


def plot_optimization(func, a, b, L, result, title,  ax=None):
    """
    Построение графика исходной функции,
    вспомогательных функций и нижней ломаной.
    """

    # Данные для отображения исходной функции
    x = np.linspace(a, b, 1500)
    y = np.array([func(value) for value in x])

    points = result["points"]

    # Построение вспомогательных функций
    auxiliary_functions = []

    for xi, yi in points:
        auxiliary = yi - L * np.abs(x - xi)
        auxiliary_functions.append(auxiliary)

    # Итоговая нижняя ломаная
    lower_polyline = np.max(auxiliary_functions, axis=0)

    # Найденный минимум
    x_min = result["x_min"]
    f_min = result["f_min"]

    # Создание графика
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))
    else:
        fig = ax.figure

    # Исходная функция
    ax.plot(
        x, y,
        label="Исходная функция",
        linewidth=2
    )

    # Вспомогательные функции
    for i, auxiliary in enumerate(auxiliary_functions):
        ax.plot(
            x,
            auxiliary,
            linestyle="--",
            alpha=0.15,
            linewidth=0.8,
            label="Вспомогательные функции" if i == 0 else None
        )

    # Нижняя ломаная
    ax.plot(
        x,
        lower_polyline,
        color="green",
        linewidth=2,
        label="Нижняя ломаная"
    )

    # Точки вычислений
    point_x = [point[0] for point in points]
    point_y = [point[1] for point in points]

    ax.scatter(
        point_x,
        point_y,
        color="black",
        s=18,
        label="Точки вычислений",
        zorder=5
    )

    # Найденный минимум
    ax.scatter(
        x_min,
        f_min,
        color="red",
        s=100,
        marker="*",
        label="Найденный минимум",
        zorder=6
    )

    # Подпись найденного минимума
    ax.annotate(
        f"x = {x_min:.5f}\nf(x) = {f_min:.5f}",
        xy=(x_min, f_min),
        xytext=(20, 25),
        textcoords="offset points",
        arrowprops=dict(arrowstyle="->")
    )

    # Оформление графика
    ax.set_title(title)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, alpha=0.3)
    ax.legend()

    # Масштаб графика
    y_min = min(np.min(y), f_min)
    y_max = max(np.max(y), f_min)
    margin = max((y_max - y_min) * 0.1, 0.5)

    ax.set_ylim(y_min - margin, y_max + margin)

    return fig