
import numpy as np


def optimize_order_quantity(config, lead_time_demands, reorder_data):
    """
    Подбирает оптимальный размер партии Q
    методом полного перебора целочисленных значений.
    """

    costs = config["costs"]
    constraints = config["constraints"]
    demand = config["demand"]
    simulation = config["simulation"]

    # Годовой спрос.
    annual_demand = (
        demand["mean_per_day"]
        * simulation["working_days_per_year"]
    )

    # Точка перезаказа и страховой запас.
    reorder_point = reorder_data["reorder_point"]
    safety_stock = reorder_data["safety_stock"]

    # Максимальный размер партии по ограничениям.
    max_by_warehouse = (
        constraints["warehouse_capacity"] - safety_stock
    )

    max_by_budget = (
        constraints["budget"] / costs["purchase_per_unit"]
    )

    max_quantity = int(
        np.floor(min(max_by_warehouse, max_by_budget))
    )

    if max_quantity < 1:
        raise ValueError(
            "Нет допустимого размера партии при заданных ограничениях."
        )

    # Средний дефицит за один цикл поставки.
    shortage_per_order = float(
        np.mean(np.maximum(lead_time_demands - reorder_point, 0))
    )
        # Теоретический оптимум без ограничений.

    theoretical_quantity = np.sqrt(
        2 * annual_demand
        * (costs["order"] + costs["shortage_per_unit"] * shortage_per_order)
        / costs["holding_per_unit_year"]
    )

    best_result = None

    # Полный перебор возможных размеров партии.
    for quantity in range(1, max_quantity + 1):

        order_cost = (
            costs["order"] * annual_demand / quantity
        )

        holding_cost = (
            costs["holding_per_unit_year"]
            * (quantity / 2 + safety_stock)
        )

        shortage_cost = (
            costs["shortage_per_unit"]
            * annual_demand / quantity
            * shortage_per_order
        )

        total_cost = (
            order_cost + holding_cost + shortage_cost
        )

        if best_result is None or total_cost < best_result["total_cost"]:
            best_result = {
                "quantity": quantity,
                "order_cost": order_cost,
                "holding_cost": holding_cost,
                "shortage_cost": shortage_cost,
                "total_cost": total_cost
            }

    best_result["max_quantity"] = max_quantity
    best_result["iterations"] = max_quantity
    best_result["shortage_per_order"] = shortage_per_order
    best_result["theoretical_quantity"] = theoretical_quantity
    
    return best_result