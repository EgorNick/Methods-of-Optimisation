import numpy as np

from functions import levy_n13, LEVY_BOUNDS
from simulated_annealing import simulated_annealing


def main():
    result = simulated_annealing(
        f=levy_n13,
        bounds=LEVY_BOUNDS,
        max_nfe=10000,
        seed=42
    )

    print("SIMULATED ANNEALING")
    print("-" * 40)

    print(f"Найденная точка: {result['x']}")
    print(f"Значение функции: {result['f']:.10f}")
    print(f"NFE: {result['nfe']}")

    print("\nИзвестный глобальный минимум:")
    print("x* = [1.0, 1.0]")
    print("f* = 0.0")

    error = abs(result["f"])

    print(f"\nОшибка: {error:.10f}")


if __name__ == "__main__":
    main()