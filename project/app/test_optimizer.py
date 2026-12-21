import json
import unittest
from pathlib import Path

import numpy as np

from optimizer import optimize_order_quantity


class TestOptimizer(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        config_path = Path(__file__).parent / "config.json"

        with open(config_path, "r", encoding="utf-8") as file:
            cls.config = json.load(file)

    def test_result_respects_budget(self):
        """Размер партии не должен превышать бюджет."""

        demands = np.array([180, 200, 220, 250, 280])

        reorder_data = {
            "reorder_point": 250,
            "safety_stock": 50
        }

        result = optimize_order_quantity(
            self.config,
            demands,
            reorder_data
        )

        purchase_cost = self.config["costs"]["purchase_per_unit"]
        budget = self.config["constraints"]["budget"]

        self.assertLessEqual(
            result["quantity"] * purchase_cost,
            budget
        )

    def test_result_respects_warehouse_capacity(self):
        """Размер партии вместе со страховым запасом
        не должен превышать вместимость склада.
        """

        demands = np.array([180, 200, 220, 250, 280])

        reorder_data = {
            "reorder_point": 250,
            "safety_stock": 50
        }

        result = optimize_order_quantity(
            self.config,
            demands,
            reorder_data
        )

        capacity = self.config["constraints"]["warehouse_capacity"]

        self.assertLessEqual(
            result["quantity"] + reorder_data["safety_stock"],
            capacity
        )

    def test_result_has_positive_quantity(self):
        """Оптимальный размер партии должен быть положительным."""

        demands = np.array([180, 200, 220, 250, 280])

        reorder_data = {
            "reorder_point": 250,
            "safety_stock": 50
        }

        result = optimize_order_quantity(
            self.config,
            demands,
            reorder_data
        )

        self.assertGreater(result["quantity"], 0)

    def test_total_cost_is_sum_of_components(self):
        """Суммарные затраты должны равняться сумме трёх составляющих."""

        demands = np.array([180, 200, 220, 250, 280])

        reorder_data = {
            "reorder_point": 250,
            "safety_stock": 50
        }

        result = optimize_order_quantity(
            self.config,
            demands,
            reorder_data
        )

        expected_total = (
            result["order_cost"]
            + result["holding_cost"]
            + result["shortage_cost"]
        )

        self.assertAlmostEqual(
            result["total_cost"],
            expected_total,
            places=6
        )
    
    def test_small_example_has_known_optimal_quantity(self):
        """Оптимизатор должен находить заранее известный ответ."""

        config = {
            "demand": {
                "mean_per_day": 10,
                "std_per_day": 0
            },
            "lead_time": {
                "mean_days": 1,
                "std_days": 0
            },
            "costs": {
                "order": 10,
                "purchase_per_unit": 1,
                "holding_per_unit_year": 2,
                "shortage_per_unit": 100
            },
            "constraints": {
                "warehouse_capacity": 100,
                "budget": 1000,
                "service_level": 0.95
            },
            "simulation": {
                "working_days_per_year": 10,
                "number_of_simulations": 100,
                "random_seed": 42
            }
        }

        demands = np.array([1, 2, 3, 4, 5])

        reorder_data = {
            "reorder_point": 100,
            "safety_stock": 0
        }

        result = optimize_order_quantity(
            config,
            demands,
            reorder_data
        )

        self.assertEqual(result["quantity"], 32)
        self.assertEqual(result["iterations"], 100)


if __name__ == "__main__":
    unittest.main()