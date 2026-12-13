import numpy as np


def levy_n13(x):
    x1 = x[0]
    x2 = x[1]

    term1 = np.sin(3 * np.pi * x1) ** 2

    term2 = (x1 - 1) ** 2 * (
        1 + np.sin(3 * np.pi * x2) ** 2
    )

    term3 = (x2 - 1) ** 2 * (
        1 + np.sin(2 * np.pi * x2) ** 2
    )

    return float(term1 + term2 + term3)


LEVY_BOUNDS = [
    (-10.0, 10.0),
    (-10.0, 10.0)
]

LEVY_GLOBAL_MINIMUM = 0.0

LEVY_GLOBAL_POINT = np.array([1.0, 1.0])