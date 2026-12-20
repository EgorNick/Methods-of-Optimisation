import numpy as np


def simulate_lead_time_demand(config):
    """
    Моделирует спрос за случайный срок поставки.

    Возвращает массив значений D_L.
    """

    demand = config["demand"]
    lead_time = config["lead_time"]
    simulation = config["simulation"]

    rng = np.random.default_rng(simulation["random_seed"])

    number_of_simulations = simulation["number_of_simulations"]

    # Генерация случайного срока поставки.
    # Отрицательные значения исключаются повторной генерацией.
    lead_times = rng.normal(
        loc=lead_time["mean_days"],
        scale=lead_time["std_days"],
        size=number_of_simulations
    )

    while np.any(lead_times < 1):
        mask = lead_times < 1

        lead_times[mask] = rng.normal(
            loc=lead_time["mean_days"],
            scale=lead_time["std_days"],
            size=np.sum(mask)
        )

    # Округляем срок поставки до целых рабочих дней.
    lead_times = np.rint(lead_times).astype(int)

    # Генерируем дневной спрос.
    # Для каждого испытания используем соответствующий срок поставки.
    daily_demands = rng.normal(
        loc=demand["mean_per_day"],
        scale=demand["std_per_day"],
        size=(number_of_simulations, int(np.max(lead_times)))
    )

    # Отрицательный спрос заменяем нулём.
    daily_demands = np.maximum(daily_demands, 0)

    # Суммируем спрос только за дни соответствующего срока поставки.
    day_numbers = np.arange(daily_demands.shape[1])

    mask = day_numbers[None, :] < lead_times[:, None]

    lead_time_demands = np.sum(
        daily_demands * mask,
        axis=1
    )

    return lead_time_demands

def calculate_demand_statistics(lead_time_demands, service_level):
    """
    Рассчитывает статистические характеристики спроса за срок поставки.
    """

    return {
        "mean": float(np.mean(lead_time_demands)),
        "std": float(np.std(lead_time_demands)),
        "quantile": float(np.quantile(lead_time_demands, service_level)),
        "max": float(np.max(lead_time_demands))
    }

def calculate_reorder_point(statistics, service_level):
    """
    Рассчитывает точку перезаказа и страховой запас.
    """

    reorder_point = statistics["quantile"]
    safety_stock = reorder_point - statistics["mean"]

    return {
        "reorder_point": reorder_point,
        "safety_stock": safety_stock
    }