import json
import unittest
from pathlib import Path
from copy import deepcopy

from validation import validate_config


class TestValidation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        config_path = Path(__file__).parent / "config.json"

        with open(config_path, "r", encoding="utf-8") as file:
            cls.config = json.load(file)

    def test_valid_config(self):
        """Корректные исходные данные должны пройти проверку."""

        config = deepcopy(self.config)

        errors = validate_config(config)

        self.assertEqual(errors, [])

    def test_negative_demand(self):
        """Отрицательный средний спрос должен вызвать ошибку."""

        config = deepcopy(self.config)
        config["demand"]["mean_per_day"] = -10

        errors = validate_config(config)

        self.assertNotEqual(errors, [])

    def test_invalid_service_level(self):
        """Уровень обслуживания должен находиться между 0 и 1."""

        config = deepcopy(self.config)
        config["constraints"]["service_level"] = 1.5

        errors = validate_config(config)

        self.assertNotEqual(errors, [])

    def test_zero_simulations(self):
        """Количество испытаний должно быть положительным."""

        config = deepcopy(self.config)
        config["simulation"]["number_of_simulations"] = 0

        errors = validate_config(config)

        self.assertNotEqual(errors, [])


if __name__ == "__main__":
    unittest.main()