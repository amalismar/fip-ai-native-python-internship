import csv
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from availability import load_availability, validate_overlaps


class TestAvailabilityManagement(unittest.TestCase):

    def create_csv(self, temp_dir, headers, rows):
        file_path = Path(temp_dir) / "test_availability.csv"

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(rows)

        return file_path

    def test_load_valid_availability(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time", "end_time"],
                [
                    ["Monday", "09:00", "11:00"],
                    ["Tuesday", "14:00", "16:00"]
                ]
            )

            availability = load_availability(file_path)

            self.assertEqual(len(availability), 2)
            self.assertEqual(availability[0]["day"], "Monday")
            self.assertEqual(
                availability[0]["start_time"].strftime("%H:%M"),
                "09:00"
            )

    def test_reject_invalid_day(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time", "end_time"],
                [["Funday", "09:00", "11:00"]]
            )

            with self.assertRaises(ValueError):
                load_availability(file_path)

    def test_reject_invalid_time_format(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time", "end_time"],
                [["Monday", "9 AM", "11:00"]]
            )

            with self.assertRaises(ValueError):
                load_availability(file_path)

    def test_reject_end_time_before_start_time(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time", "end_time"],
                [["Monday", "14:00", "12:00"]]
            )

            with self.assertRaises(ValueError):
                load_availability(file_path)

    def test_reject_equal_start_and_end_times(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time", "end_time"],
                [["Monday", "10:00", "10:00"]]
            )

            with self.assertRaises(ValueError):
                load_availability(file_path)

    def test_reject_overlapping_availability(self):
        availability = [
            {
                "day": "Monday",
                "start_time": load_availability_time("09:00"),
                "end_time": load_availability_time("11:00")
            },
            {
                "day": "Monday",
                "start_time": load_availability_time("10:00"),
                "end_time": load_availability_time("12:00")
            }
        ]

        with self.assertRaises(ValueError):
            validate_overlaps(availability)

    def test_allow_non_overlapping_periods(self):
        availability = [
            {
                "day": "Monday",
                "start_time": load_availability_time("09:00"),
                "end_time": load_availability_time("11:00")
            },
            {
                "day": "Monday",
                "start_time": load_availability_time("11:00"),
                "end_time": load_availability_time("13:00")
            }
        ]

        validate_overlaps(availability)

    def test_reject_missing_csv_columns(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                ["day", "start_time"],
                [["Monday", "09:00"]]
            )

            with self.assertRaises(ValueError):
                load_availability(file_path)


def load_availability_time(time_string):
    from datetime import datetime
    return datetime.strptime(time_string, "%H:%M").time()


if __name__ == "__main__":
    unittest.main()