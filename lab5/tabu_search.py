import numpy as np


def tabu_search(
    f,
    bounds,
    max_nfe=10000,
    seed=None,
    step_size=0.1,
    tabu_radius=0.5,
    max_tabu=30,
    candidates_count=40
):
    """Поиск с запретами (Tabu Search)."""

    rng = np.random.default_rng(seed)

    bounds = np.asarray(bounds, dtype=float)
    lower = bounds[:, 0]
    upper = bounds[:, 1]
    widths = upper - lower

    if max_nfe < 1:
        raise ValueError("max_nfe должен быть не меньше 1")
    if np.any(widths <= 0):
        raise ValueError("Некорректные границы поиска")
    if step_size <= 0 or tabu_radius <= 0:
        raise ValueError("step_size и tabu_radius должны быть положительными")
    if max_tabu < 1 or candidates_count < 1:
        raise ValueError("max_tabu и candidates_count должны быть положительными")

    # Начальная точка
    current_x = rng.uniform(lower, upper)
    current_f = float(f(current_x))
    nfe = 1

    best_x = current_x.copy()
    best_f = current_f

    # Память запрещённых областей
    tabu_zones = [current_x.copy()]

    history = [best_f]
    snapshots = [current_x.copy()]

    while nfe < max_nfe:
        candidates = []

        # Генерация и оценка кандидатов
        for _ in range(candidates_count):
            if nfe >= max_nfe:
                break

            candidate_x = current_x + rng.normal(
                loc=0.0,
                scale=step_size * widths
            )

            candidate_x = np.clip(candidate_x, lower, upper)

            candidate_f = float(f(candidate_x))
            nfe += 1

            # Сначала проверяем улучшение относительно рекорда.
            # Признак сохраняется до обновления best_f.
            aspiration = candidate_f < best_f

            if aspiration:
                best_x = candidate_x.copy()
                best_f = candidate_f

            history.append(best_f)
            snapshots.append(candidate_x.copy())

            candidates.append(
                (candidate_x, candidate_f, aspiration)
            )

        # Сортировка кандидатов по значению целевой функции
        candidates.sort(key=lambda item: item[1])

        selected = None

        # Выбор следующей точки
        for candidate_x, candidate_f, aspiration in candidates:

            forbidden = any(
                np.linalg.norm(candidate_x - zone) < tabu_radius
                for zone in tabu_zones
            )

            # Кандидат принимается, если он не запрещён
            # или удовлетворяет критерию аспирации.
            if not forbidden or aspiration:
                selected = (candidate_x, candidate_f)
                break

        if selected is not None:
            current_x, current_f = selected

            # Добавляем новую точку в Tabu-память
            tabu_zones.append(current_x.copy())

            if len(tabu_zones) > max_tabu:
                tabu_zones.pop(0)

        elif nfe < max_nfe:
            # Перезапуск, если все кандидаты запрещены
            current_x = rng.uniform(lower, upper)
            current_f = float(f(current_x))
            nfe += 1

            if current_f < best_f:
                best_x = current_x.copy()
                best_f = current_f

            history.append(best_f)
            snapshots.append(current_x.copy())

            tabu_zones.append(current_x.copy())

            if len(tabu_zones) > max_tabu:
                tabu_zones.pop(0)

    return {
        "x": best_x,
        "f": best_f,
        "nfe": nfe,
        "history": np.asarray(history),
        "snapshots": np.asarray(snapshots)
    }