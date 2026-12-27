
import time
import math


def optimize(func, a, b, eps, L, max_iterations=100000):
    """
    Поиск глобального минимума методом ломаных (Пиявского).

    func - оптимизируемая функция;
    a, b - границы отрезка;
    eps - требуемая точность;
    L - константа Липшица;
    max_iterations - максимальное число итераций.
    """

    if a >= b:
        raise ValueError("Левая граница должна быть меньше правой.")

    if eps <= 0 or L <= 0:
        raise ValueError("Точность и L должны быть положительными.")

    if max_iterations <= 0:
        raise ValueError("Число итераций должно быть положительным.")

    start_time = time.perf_counter()

    def evaluate(x):
        value = float(func(x))

        if not math.isfinite(value):
            raise ValueError(
                f"Функция вернула некорректное значение в точке {x}."
            )

        return value

    # Начальные точки
    points = [
        (a, evaluate(a)),
        (b, evaluate(b))
    ]

    history = []
    iterations = 0
    converged = False
    stop_reason = "Достигнут предел итераций."

    while iterations < max_iterations:

        points.sort(key=lambda point: point[0])

        # Ищем лучшую найденную точку
        best_x, best_y = min(points, key=lambda p: p[1])

        # Рассчитываем характеристики всех интервалов
        intervals = []

        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]

            r = (y1 + y2) / 2 - L * (x2 - x1) / 2

            x_new = (
                (x1 + x2) / 2
                - (y2 - y1) / (2 * L)
            )

            intervals.append((r, x_new, i))

        # Глобальная нижняя оценка
        min_r, x_new, interval_index = min(
            intervals,
            key=lambda item: item[0]
        )

        # Оценка точности
        error = best_y - min_r

        if error <= eps:
            converged = True
            stop_reason = "Требуемая точность достигнута."
            break

        x1, y1 = points[interval_index]
        x2, y2 = points[interval_index + 1]

        # Защита от потери точности вычислений
        if not (x1 < x_new < x2):
            stop_reason = (
                "Невозможно получить новую внутреннюю точку."
            )
            break

        # Вычисляем функцию в новой точке
        y_new = evaluate(x_new)

        points.append((x_new, y_new))
        iterations += 1

        history.append({
            "iteration": iterations,
            "x_new": x_new,
            "f_new": y_new,
            "lower_bound": min_r,
            "best_x": min(points, key=lambda p: p[1])[0],
            "best_y": min(points, key=lambda p: p[1])[1],
            "error": error
        })

    # Итоговая сортировка
    points.sort(key=lambda point: point[0])

    # Итоговый минимум
    best_x, best_y = min(points, key=lambda p: p[1])

    # Пересчитываем глобальную нижнюю оценку
    final_bounds = []

    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]

        r = (y1 + y2) / 2 - L * (x2 - x1) / 2
        final_bounds.append(r)

    lower_bound = min(final_bounds)
    final_error = best_y - lower_bound

    elapsed_time = time.perf_counter() - start_time

    return {
        "x_min": best_x,
        "f_min": best_y,
        "iterations": iterations,
        "time": elapsed_time,
        "points": points,
        "history": history,
        "lower_bound": lower_bound,
        "error": final_error,
        "converged": converged,
        "stop_reason": stop_reason
    }