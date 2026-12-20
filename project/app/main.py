import json
from pathlib import Path
from optimizer import optimize_order_quantity
from logger import save_results
from validation import validate_config
from demand_model import (
    simulate_lead_time_demand,
    calculate_demand_statistics,
    calculate_reorder_point
)

def load_config():
    """Загружает исходные параметры из config.json."""

    config_path = Path(__file__).parent / "config.json"

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    # Загрузка параметров
    config = load_config()

    # Проверка параметров
    errors = validate_config(config)

    if errors:
        print("Обнаружены ошибки в исходных данных:")

        for error in errors:
            print(f"- {error}")

        return

    print("Исходные данные успешно загружены.")
    print("Проверка корректности пройдена.")

        # Моделирование спроса за случайный срок поставки.
    lead_time_demands = simulate_lead_time_demand(config)

    # Расчёт статистических характеристик.
    service_level = config["constraints"]["service_level"]
    statistics = calculate_demand_statistics(
        lead_time_demands,
        service_level
    )

    # Расчёт точки перезаказа и страхового запаса.
    reorder_data = calculate_reorder_point(statistics, service_level)

    print("\nРезультаты моделирования спроса:")
    print(f"Средний спрос за срок поставки: {statistics['mean']:.2f} шт.")
    print(f"Стандартное отклонение: {statistics['std']:.2f} шт.")
    print(f"Квантиль при уровне обслуживания {service_level:.0%}: "
          f"{statistics['quantile']:.2f} шт.")
    print(f"Максимальный смоделированный спрос: {statistics['max']:.2f} шт.")

    print("\nПараметры управления запасами:")
    print(f"Точка перезаказа: {reorder_data['reorder_point']:.2f} шт.")
    print(f"Страховой запас: {reorder_data['safety_stock']:.2f} шт.")

        # Оптимизация размера партии заказа.
    optimization_result = optimize_order_quantity(
        config,
        lead_time_demands,
        reorder_data
    )

    print("\nРезультаты оптимизации:")
    print(f"Допустимый диапазон Q: 1–{optimization_result['max_quantity']} шт.")
    print(
        f"Теоретический размер без ограничений: " 
        f"{optimization_result['theoretical_quantity']:.2f} шт."
        )
    print(f"Оптимальный размер заказа: {optimization_result['quantity']} шт.")

    print("\nГодовые затраты:")
    print(f"Оформление заказов: {optimization_result['order_cost']:.2f} руб.")
    print(f"Хранение запасов: {optimization_result['holding_cost']:.2f} руб.")
    print(f"Дефицит: {optimization_result['shortage_cost']:.2f} руб.")
    print(f"Суммарные затраты: {optimization_result['total_cost']:.2f} руб.")
        # Сохранение результатов расчёта.
    save_results(
        config,
        statistics,
        reorder_data,
        optimization_result
    )


if __name__ == "__main__":
    main()