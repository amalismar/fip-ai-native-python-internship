import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from priorities import calculate_priority_score, rank_subjects


class TestPriorityCalculations(unittest.TestCase):

    def test_high_priority_score(self):
        subject = {
            "subject_id": "S01",
            "subject_name": "Mathematics",
            "priority": "High",
            "weekly_hours": 5,
            "confidence_score": 3
        }

        score = calculate_priority_score(subject)

        self.assertEqual(score, 5)

    def test_medium_priority_score(self):
        subject = {
            "subject_id": "S02",
            "subject_name": "Biology",
            "priority": "Medium",
            "weekly_hours": 3,
            "confidence_score": 4
        }

        score = calculate_priority_score(subject)

        self.assertEqual(score, 3)

    def test_low_priority_score(self):
        subject = {
            "subject_id": "S03",
            "subject_name": "Computer Studies",
            "priority": "Low",
            "weekly_hours": 2,
            "confidence_score": 5
        }

        score = calculate_priority_score(subject)

        self.assertEqual(score, 1)

    def test_rank_subjects_by_priority_score(self):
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
            },
            {
                "subject_id": "S03",
                "subject_name": "Computer Studies",
                "priority": "Low",
                "weekly_hours": 2,
                "confidence_score": 5
            }
        ]

        rankings = rank_subjects(subjects)

        self.assertEqual(
            rankings[0]["subject_name"],
            "Biology"
        )

        self.assertEqual(
            rankings[-1]["subject_name"],
            "Computer Studies"
        )

    def test_higher_weekly_hours_break_tie(self):
        subjects = [
            {
                "subject_id": "S01",
                "subject_name": "Biology",
                "priority": "High",
                "weekly_hours": 3,
                "confidence_score": 3
            },
            {
                "subject_id": "S02",
                "subject_name": "Mathematics",
                "priority": "High",
                "weekly_hours": 5,
                "confidence_score": 3
            }
        ]

        rankings = rank_subjects(subjects)

        self.assertEqual(
            rankings[0]["subject_name"],
            "Mathematics"
        )

    def test_rankings_default_to_zero_missed_hours(self):
        subjects = [
            {
                "subject_id": "S01",
                "subject_name": "Mathematics",
                "priority": "High",
                "weekly_hours": 5,
                "confidence_score": 3
            }
        ]

        rankings = rank_subjects(subjects)

        self.assertEqual(rankings[0]["missed_hours"], 0)


if __name__ == "__main__":
    unittest.main()