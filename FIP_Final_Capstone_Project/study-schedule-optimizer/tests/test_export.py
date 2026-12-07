import csv
import tempfile
import unittest
import sys
from pathlib import Path
from datetime import datetime

# Add the src folder to Python's import path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from export import export_timetable


class TestTimetableExport(unittest.TestCase):

    def test_empty_timetable_export(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "empty_timetable.csv"

            export_timetable(
                timetable=[],
                remaining_hours={},
                file_path=file_path
            )

            self.assertTrue(file_path.exists())

            with open(file_path, "r", newline="") as file:
                rows = list(csv.reader(file))

            self.assertEqual(
                rows[0],
                ["Day", "Start Time", "End Time", "Subject"]
            )

            self.assertIn(
                ["UNALLOCATED STUDY HOURS"],
                rows
            )

    def test_export_timetable_sessions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "timetable.csv"

            timetable = [
                {
                    "day": "Monday",
                    "start_time": datetime.strptime(
                        "09:00", "%H:%M"
                    ).time(),
                    "end_time": datetime.strptime(
                        "10:00", "%H:%M"
                    ).time(),
                    "subject_name": "Mathematics"
                }
            ]

            export_timetable(
                timetable,
                {},
                file_path
            )

            with open(file_path, "r", newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertIn(
                ["Monday", "09:00", "10:00", "Mathematics"],
                rows
            )

    def test_export_unallocated_study_hours(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "timetable.csv"

            export_timetable(
                timetable=[],
                remaining_hours={
                    "S01": 3,
                    "S02": 0,
                    "S03": 2
                },
                file_path=file_path
            )

            with open(file_path, "r", newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertIn(["S01", "3"], rows)
            self.assertIn(["S03", "2"], rows)
            self.assertNotIn(["S02", "0"], rows)

    def test_export_creates_missing_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = (
                Path(temp_dir) / "new_folder" / "timetable.csv"
            )

            export_timetable(
                timetable=[],
                remaining_hours={},
                file_path=file_path
            )

            self.assertTrue(file_path.exists())


if __name__ == "__main__":
    unittest.main()