import numpy as np


def simulated_annealing(
    f,
    bounds,
    max_nfe=10000,
    seed=None,
    initial_temperature=10.0,
    cooling_rate=0.995,
    step_size=0.1
):
    """Алгоритм имитации отжига."""

    rng = np.random.default_rng(seed)

    bounds = np.asarray(bounds, dtype=float)
    lower = bounds[:, 0]
    upper = bounds[:, 1]
    widths = upper - lower

    if max_nfe < 1:
        raise ValueError("max_nfe должен быть не меньше 1")
    if np.any(widths <= 0):
        raise ValueError("Некорректные границы поиска")
    if initial_temperature <= 0:
        raise ValueError("Температура должна быть положительной")
    if not 0 < cooling_rate < 1:
        raise ValueError("cooling_rate должен быть между 0 и 1")
    if step_size <= 0:
        raise ValueError("step_size должен быть положительным")

    current_x = rng.uniform(lower, upper)
    current_f = float(f(current_x))
    nfe = 1

    best_x = current_x.copy()
    best_f = current_f

    history = [best_f]
    snapshots = [current_x.copy()]

    temperature = initial_temperature

    while nfe < max_nfe:
        candidate_x = current_x + rng.normal(
            loc=0.0,
            scale=step_size * widths
        )

        candidate_x = np.clip(candidate_x, lower, upper)

        candidate_f = float(f(candidate_x))
        nfe += 1

        delta = candidate_f - current_f

        if delta < 0:
            accept = True
        else:
            probability = np.exp(
                -delta / max(temperature, 1e-12)
            )
            accept = rng.random() < probability

        if accept:
            current_x = candidate_x.copy()
            current_f = candidate_f

        if candidate_f < best_f:
            best_x = candidate_x.copy()
            best_f = candidate_f

        history.append(best_f)
        snapshots.append(candidate_x.copy())

        temperature *= cooling_rate

    return {
        "x": best_x,
        "f": best_f,
        "nfe": nfe,
        "history": np.asarray(history),
        "snapshots": np.asarray(snapshots)
    }