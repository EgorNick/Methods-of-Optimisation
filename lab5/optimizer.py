import numpy as np


def optimize(
    f,
    bounds,
    max_nfe=10000,
    seed=None,
    constraints=None,
    initial_temperature=10.0,
    cooling_rate=0.995,
    step_size=0.1,
    tabu_radius=0.5,
    max_tabu=30,
    candidates_count=20,
    switch_interval=100
):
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
    if step_size <= 0 or tabu_radius <= 0:
        raise ValueError("step_size и tabu_radius должны быть положительными")
    if max_tabu < 1 or candidates_count < 1 or switch_interval < 1:
        raise ValueError("Параметры поиска должны быть положительными")

    # Начальная точка
    current_x = rng.uniform(lower, upper)
    current_f = float(f(current_x))
    nfe = 1

    best_x = current_x.copy()
    best_f = current_f

    temperature = initial_temperature
    tabu_zones = []

    # Начальное состояние истории после первого вычисления
    history = [best_f]
    snapshots = [current_x.copy()]
    switches = []
    previous_method = None

    while nfe < max_nfe:

        # Чередование методов по числу вычислений функции
        phase = nfe // switch_interval

        if phase % 2 == 0:
            method = "Simulated Annealing"
        else:
            method = "Tabu Search"

        if method != previous_method:
            switches.append({
                "nfe": nfe,
                "method": method,
                "best_f": best_f
            })
            previous_method = method

        phase_end = min(
            (phase + 1) * switch_interval,
            max_nfe
        )

        # ---------------------------------
        # 1. SIMULATED ANNEALING
        # ---------------------------------
        if method == "Simulated Annealing":

            candidate_x = current_x + rng.normal(
                0,
                step_size * widths
            )
            candidate_x = np.clip(candidate_x, lower, upper)

            candidate_f = float(f(candidate_x))
            nfe += 1

            # Обновляем лучшее решение независимо от принятия шага
            if candidate_f < best_f:
                best_x = candidate_x.copy()
                best_f = candidate_f

            history.append(best_f)
            snapshots.append(candidate_x.copy())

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

            temperature *= cooling_rate

        # ---------------------------------
        # 2. TABU SEARCH
        # ---------------------------------
        else:

            # Запоминаем исследуемую область
            already_known = any(
                np.linalg.norm(current_x - zone) < tabu_radius * 0.5
                for zone in tabu_zones
            )

            if not already_known:
                tabu_zones.append(current_x.copy())

                if len(tabu_zones) > max_tabu:
                    tabu_zones.pop(0)

            batch_size = min(
                candidates_count,
                phase_end - nfe,
                max_nfe - nfe
            )

            candidates = []

            for _ in range(batch_size):
                candidate_x = current_x + rng.normal(
                    0,
                    step_size * widths
                )
                candidate_x = np.clip(
                    candidate_x,
                    lower,
                    upper
                )

                candidate_f = float(f(candidate_x))
                nfe += 1

                # Критерий аспирации: разрешаем новый глобальный рекорд
                aspiration = candidate_f < best_f

                if aspiration:
                    best_x = candidate_x.copy()
                    best_f = candidate_f

                history.append(best_f)
                snapshots.append(candidate_x.copy())

                candidates.append(
                    (candidate_x, candidate_f, aspiration)
                )

            candidates.sort(key=lambda item: item[1])

            for candidate_x, candidate_f, aspiration in candidates:
                forbidden = any(
                    np.linalg.norm(candidate_x - zone) < tabu_radius
                    for zone in tabu_zones
                )

                if not forbidden or aspiration:
                    current_x = candidate_x.copy()
                    current_f = candidate_f
                    break

    return {
        "x": best_x,
        "f": best_f,
        "nfe": nfe,
        "history": np.asarray(history),
        "switches": switches,
        "snapshots": np.asarray(snapshots)
    }
