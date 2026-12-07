import csv
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from priorities import load_missed_goals, calculate_priority_score, rank_subjects


class TestAdaptivePrioritisation(unittest.TestCase):

    def test_load_valid_missed_goals(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missed_goals.csv"

            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["subject_id", "missed_hours"])
                writer.writerow(["S01", "2"])
                writer.writerow(["S02", "3"])

            missed_goals = load_missed_goals(file_path)

            self.assertEqual(missed_goals, {
                "S01": 2.0,
                "S02": 3.0
            })

    def test_reject_negative_missed_hours(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missed_goals.csv"

            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["subject_id", "missed_hours"])
                writer.writerow(["S01", "-2"])

            with self.assertRaises(ValueError):
                load_missed_goals(file_path)

    def test_reject_invalid_missed_hours(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missed_goals.csv"

            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["subject_id", "missed_hours"])
                writer.writerow(["S01", "abc"])

            with self.assertRaises(ValueError):
                load_missed_goals(file_path)

    def test_reject_duplicate_subject_entries(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missed_goals.csv"

            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["subject_id", "missed_hours"])
                writer.writerow(["S01", "2"])
                writer.writerow(["S01", "3"])

            with self.assertRaises(ValueError):
                load_missed_goals(file_path)

    def test_missed_hours_increase_priority_score(self):
        subject = {
            "subject_id": "S01",
            "subject_name": "Mathematics",
            "priority": "Medium",
            "weekly_hours": 5,
            "confidence_score": 4
        }

        normal_score = calculate_priority_score(subject)
        adaptive_score = calculate_priority_score(subject, 2)

        self.assertGreater(adaptive_score, normal_score)

    def test_missed_goal_adjustment_has_maximum_limit(self):
        subject = {
            "subject_id": "S01",
            "subject_name": "Mathematics",
            "priority": "Medium",
            "weekly_hours": 5,
            "confidence_score": 4
        }

        score = calculate_priority_score(subject, 10)

        self.assertEqual(score, 9)

    def test_missed_goals_can_change_subject_ranking(self):
        subjects = [
            {
                "subject_id": "S01",
                "subject_name": "Mathematics",
                "priority": "Medium",
                "weekly_hours": 5,
                "confidence_score": 4
            },
            {
                "subject_id": "S02",
                "subject_name": "Biology",
                "priority": "High",
                "weekly_hours": 3,
                "confidence_score": 3
            }
        ]

        rankings = rank_subjects(
            subjects,
            {"S01": 3}
        )

        self.assertEqual(
            rankings[0]["subject_name"],
            "Mathematics"
        )


if __name__ == "__main__":
    unittest.main()