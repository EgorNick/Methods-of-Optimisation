from datetime import datetime
import json
from pathlib import Path


def save_results(config, statistics, reorder_data, optimization_result):
    """
    Сохраняет результаты расчёта в JSON-файл.
    """

    results = {
        "calculation_date": datetime.now().isoformat(
            timespec="seconds"
        ),
        "input_parameters": config,
        "demand_statistics": statistics,
        "inventory_parameters": reorder_data,
        "optimization_results": optimization_result
    }

    output_path = Path(__file__).parent / "results.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"\nРезультаты сохранены в файл: {output_path.name}")