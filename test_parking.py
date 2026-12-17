import unittest
from parking import calculate_fee


class ParkingFeeTests(unittest.TestCase):

    def test_first_hour_fee(self):
        entry = "2026-12-17T10:00:00"
        exit = "2026-12-17T11:00:00"

        result = calculate_fee(entry, exit)

        self.assertEqual(result, 2.00)

    def test_three_hour_fee(self):
        entry = "2026-12-17T10:00:00"
        exit = "2026-12-17T13:00:00"

        result = calculate_fee(entry, exit)

        self.assertEqual(result, 5.00)

    def test_maximum_daily_fee(self):
        entry = "2026-12-17T10:00:00"
        exit = "2026-12-17T22:00:00"

        result = calculate_fee(entry, exit)

        self.assertEqual(result, 15.00)


if __name__ == "__main__":
    unittest.main()
