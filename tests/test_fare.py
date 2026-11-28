import subprocess
import sys
import unittest
from pathlib import Path

from scripts.fare import fare_from_km

ROOT = Path(__file__).resolve().parents[1]


class FareTests(unittest.TestCase):
    def test_upper_bound_is_inclusive_at_each_band(self):
        for km, price in (
            (4, 3), (8, 4), (12, 5), (16, 6), (23, 7), (30, 8),
            (40, 9), (50, 10), (65, 11), (80, 12), (95, 13),
            (110, 14), (125, 15), (140, 16),
        ):
            with self.subTest(km=km):
                self.assertEqual(fare_from_km(km - 0.001), price)
                self.assertEqual(fare_from_km(km), price)
                self.assertEqual(fare_from_km(km + 0.001), price + 1)

    def test_cli_reports_new_fares_for_batch_input(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/fare.py"),
             "50", "50.001", "65", "65.001", "80"],
            check=True, capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.stdout.splitlines(), [
            "50.0 km -> 10 元",
            "50.001 km -> 11 元",
            "65.0 km -> 11 元",
            "65.001 km -> 12 元",
            "80.0 km -> 12 元",
        ])


if __name__ == "__main__":
    unittest.main()
