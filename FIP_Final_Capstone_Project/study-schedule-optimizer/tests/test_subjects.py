import csv
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from subjects import (
    load_subjects,
    validate_unique_subjects,
    calculate_total_hours
)


class TestSubjectManagement(unittest.TestCase):

    def create_csv(self, temp_dir, headers, rows):
        file_path = Path(temp_dir) / "test_subjects.csv"

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(rows)

        return file_path

    def test_load_valid_subjects(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                [
                    "subject_id",
                    "subject_name",
                    "priority",
                    "weekly_hours",
                    "confidence_score"
                ],
                [
                    ["S01", "Mathematics", "High", "5", "3"],
                    ["S02", "Biology", "Medium", "3", "4"]
                ]
            )

            subjects = load_subjects(file_path)

            self.assertEqual(len(subjects), 2)
            self.assertEqual(subjects[0]["subject_name"], "Mathematics")
            self.assertEqual(subjects[0]["weekly_hours"], 5.0)

    def test_reject_invalid_priority(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                [
                    "subject_id",
                    "subject_name",
                    "priority",
                    "weekly_hours",
                    "confidence_score"
                ],
                [["S01", "Mathematics", "Urgent", "5", "3"]]
            )

            with self.assertRaises(ValueError):
                load_subjects(file_path)

    def test_reject_non_positive_weekly_hours(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                [
                    "subject_id",
                    "subject_name",
                    "priority",
                    "weekly_hours",
                    "confidence_score"
                ],
                [["S01", "Mathematics", "High", "0", "3"]]
            )

            with self.assertRaises(ValueError):
                load_subjects(file_path)

    def test_reject_invalid_confidence_score(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = self.create_csv(
                temp_dir,
                [
                    "subject_id",
                    "subject_name",
                    "priority",
                    "weekly_hours",
                    "confidence_score"
                ],
                [["S01", "Mathematics", "High", "5", "7"]]
            )

            with self.assertRaises(ValueError):
                load_subjects(file_path)

    def test_reject_duplicate_subject_ids(self):
        subjects = [
            {"subject_id": "S01", "subject_name": "Mathematics"},
            {"subject_id": "S01", "subject_name": "Biology"}
        ]

        with self.assertRaises(ValueError):
            validate_unique_subjects(subjects)

    def test_reject_duplicate_subject_names(self):
        subjects = [
            {"subject_id": "S01", "subject_name": "Mathematics"},
            {"subject_id": "S02", "subject_name": "mathematics"}
        ]

        with self.assertRaises(ValueError):
            validate_unique_subjects(subjects)

    def test_calculate_total_hours(self):
        subjects = [
            {"weekly_hours": 5.0},
            {"weekly_hours": 3.0},
            {"weekly_hours": 2.0}
        ]

        total = calculate_total_hours(subjects)

        self.assertEqual(total, 10.0)


if __name__ == "__main__":
    unittest.main()