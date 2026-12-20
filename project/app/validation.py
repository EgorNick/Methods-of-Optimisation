def validate_config(config):
    """
    Проверяет корректность исходных параметров модели.

    Возвращает список обнаруженных ошибок.
    Если список пустой, исходные данные корректны.
    """

    errors = []

    # Проверка структуры конфигурации
    required_sections = [
        "demand",
        "lead_time",
        "costs",
        "constraints",
        "simulation"
    ]

    for section in required_sections:
        if section not in config or not isinstance(config[section], dict):
            errors.append(f"Отсутствует раздел или неверный формат: {section}")

    if errors:
        return errors

    demand = config["demand"]
    lead_time = config["lead_time"]
    costs = config["costs"]
    constraints = config["constraints"]
    simulation = config["simulation"]

    def is_number(value):
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    # Проверка спроса
    for name in ("mean_per_day", "std_per_day"):
        value = demand.get(name)

        if not is_number(value) or value <= 0:
            errors.append(f"demand.{name} должен быть положительным числом")

    # Проверка срока поставки
    for name in ("mean_days", "std_days"):
        value = lead_time.get(name)

        if not is_number(value) or value <= 0:
            errors.append(f"lead_time.{name} должен быть положительным числом")

    # Проверка затрат
    for name in (
        "order",
        "purchase_per_unit",
        "holding_per_unit_year",
        "shortage_per_unit"
    ):
        value = costs.get(name)

        if not is_number(value) or value < 0:
            errors.append(f"costs.{name} должен быть неотрицательным числом")

    # Закупочная цена должна быть положительной
    purchase_price = costs.get("purchase_per_unit")

    if is_number(purchase_price) and purchase_price <= 0:
        errors.append("Закупочная цена должна быть больше нуля")

    # Проверка ограничений
    capacity = constraints.get("warehouse_capacity")
    budget = constraints.get("budget")
    service_level = constraints.get("service_level")

    if not is_number(capacity) or capacity <= 0:
        errors.append("Вместимость склада должна быть положительным числом")

    if not is_number(budget) or budget < 0:
        errors.append("Бюджет должен быть неотрицательным числом")

    if (
        not is_number(service_level)
        or not 0 < service_level < 1
    ):
        errors.append("Уровень обслуживания должен находиться между 0 и 1")

    # Проверка параметров моделирования
    simulations = simulation.get("number_of_simulations")
    seed = simulation.get("random_seed")
    working_days = simulation.get("working_days_per_year")

    if (
        not isinstance(simulations, int)
        or isinstance(simulations, bool)
        or simulations <= 0
    ):
        errors.append("Количество испытаний должно быть положительным целым числом")

    if (
        not isinstance(seed, int)
        or isinstance(seed, bool)
        or seed < 0
    ):
        errors.append("random_seed должен быть неотрицательным целым числом")

    if (
        not isinstance(working_days, int)
        or isinstance(working_days, bool)
        or working_days <= 0
    ):
        errors.append("Количество рабочих дней должно быть положительным целым числом")

    return errors