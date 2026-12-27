
import math


# Целевая функция
def objective_function(x, y):
    return x ** 2 + y ** 2


# Ограничение
def constraint(x, y):
    return x ** 2 + 2 * y ** 2 - 8


# Частные производные функции Лагранжа
def lagrange_derivatives(x, y, lam):
    derivative_x = 2 * x * (1 + lam)
    derivative_y = 2 * y * (1 + 2 * lam)
    derivative_lam = constraint(x, y)

    return derivative_x, derivative_y, derivative_lam


# Решение системы уравнений Лагранжа
def solve_lagrange():
    candidates = []

    # Случай 1: x = 0
    # Из ограничения: 2 * y^2 = 8
    # Следовательно, y = ±2
    # Из производной по y: lambda = -1/2

    x = 0
    lam = -0.5
    y = math.sqrt(8 / 2)

    candidates.append((x, y, lam))
    candidates.append((x, -y, lam))

    # Случай 2: y = 0
    # Из ограничения: x^2 = 8
    # Следовательно, x = ±sqrt(8)
    # Из производной по x: lambda = -1

    y = 0
    lam = -1
    x = math.sqrt(8)

    candidates.append((x, y, lam))
    candidates.append((-x, y, lam))

    return candidates


# Проверка найденных решений системы
def check_candidates(candidates):
    results = []

    for x, y, lam in candidates:
        derivatives = lagrange_derivatives(x, y, lam)

        if all(abs(value) < 1e-9 for value in derivatives):
            value = objective_function(x, y)
            results.append((x, y, lam, value))

    return results


# Определение минимума и максимума
def find_extremes(results):
    minimum_value = min(point[3] for point in results)
    maximum_value = max(point[3] for point in results)

    minimum_points = [
        point for point in results
        if abs(point[3] - minimum_value) < 1e-9
    ]

    maximum_points = [
        point for point in results
        if abs(point[3] - maximum_value) < 1e-9
    ]

    return minimum_points, maximum_points


# Основная программа
def main():
    print("МЕТОД МНОЖИТЕЛЕЙ ЛАГРАНЖА")
    print("=" * 50)

    candidates = solve_lagrange()
    results = check_candidates(candidates)

    print("\nНАЙДЕННЫЕ РЕШЕНИЯ СИСТЕМЫ ЛАГРАНЖА")
    print("=" * 50)

    for x, y, lam, value in results:
        print(f"x = {x:.6f}")
        print(f"y = {y:.6f}")
        print(f"lambda = {lam:.6f}")
        print(f"f(x, y) = {value:.6f}")
        print("-" * 30)

    minimum_points, maximum_points = find_extremes(results)

    print("\nРЕЗУЛЬТАТЫ ОПТИМИЗАЦИИ")
    print("=" * 50)

    print("\nУсловный минимум:")
    for point in minimum_points:
        print(f"Точка: ({point[0]:.6f}; {point[1]:.6f})")
    print(f"Значение функции: {minimum_points[0][3]:.6f}")

    print("\nУсловный максимум:")
    for point in maximum_points:
        print(f"Точка: ({point[0]:.6f}; {point[1]:.6f})")
    print(f"Значение функции: {maximum_points[0][3]:.6f}")


if __name__ == "__main__":
    main()