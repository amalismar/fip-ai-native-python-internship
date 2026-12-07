import sys
import unittest
from pathlib import Path
from datetime import datetime

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from scheduler import generate_schedule, validate_schedule


def make_time(value):
    return datetime.strptime(value, "%H:%M").time()


class TestScheduleGeneration(unittest.TestCase):

    def setUp(self):
        self.availability = [
            {
                "day": "Monday",
                "start_time": make_time("09:00"),
                "end_time": make_time("13:00")
            },
            {
                "day": "Tuesday",
                "start_time": make_time("10:00"),
                "end_time": make_time("12:00")
            }
        ]

        self.subjects = [
            {
                "subject_id": "S01",
                "subject_name": "Mathematics",
                "priority": "High",
                "weekly_hours": 2,
                "confidence_score": 3
            },
            {
                "subject_id": "S02",
                "subject_name": "Biology",
                "priority": "Medium",
                "weekly_hours": 1,
                "confidence_score": 4
            }
        ]

    def test_generate_schedule(self):
        timetable, remaining_hours = generate_schedule(
            self.availability,
            self.subjects
        )

        self.assertEqual(len(timetable), 3)
        self.assertEqual(remaining_hours["S01"], 0)
        self.assertEqual(remaining_hours["S02"], 0)

    def test_schedule_respects_subject_priority(self):
        timetable, remaining_hours = generate_schedule(
            self.availability,
            self.subjects
        )

        self.assertEqual(
            timetable[0]["subject_name"],
            "Mathematics"
        )

    def test_schedule_does_not_exceed_available_slots(self):
        timetable, remaining_hours = generate_schedule(
            self.availability,
            self.subjects
        )

        self.assertLessEqual(len(timetable), 4)

    def test_unallocated_hours_when_availability_is_insufficient(self):
        limited_availability = [
            {
                "day": "Monday",
                "start_time": make_time("09:00"),
                "end_time": make_time("10:00")
            }
        ]

        timetable, remaining_hours = generate_schedule(
            limited_availability,
            self.subjects
        )

        self.assertEqual(len(timetable), 1)
        self.assertGreater(remaining_hours["S01"], 0)

    def test_generated_schedule_passes_validation(self):
        timetable, remaining_hours = generate_schedule(
            self.availability,
            self.subjects
        )

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertEqual(errors, [])


class TestScheduleValidation(unittest.TestCase):

    def setUp(self):
        self.availability = [
            {
                "day": "Monday",
                "start_time": make_time("09:00"),
                "end_time": make_time("13:00")
            }
        ]

    def create_session(self, subject, start, end):
        return {
            "day": "Monday",
            "start_time": make_time(start),
            "end_time": make_time(end),
            "subject_name": subject
        }

    def test_reject_session_outside_availability(self):
        timetable = [
            self.create_session("Mathematics", "08:00", "09:00")
        ]

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertTrue(
            any("outside availability" in error for error in errors)
        )

    def test_reject_invalid_session_duration(self):
        timetable = [
            self.create_session("Mathematics", "09:00", "09:30")
        ]

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertTrue(
            any("Invalid session duration" in error for error in errors)
        )

    def test_reject_overlapping_sessions(self):
        timetable = [
            self.create_session("Mathematics", "09:00", "10:00"),
            self.create_session("Biology", "09:30", "10:30")
        ]

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertTrue(
            any("Overlapping sessions" in error for error in errors)
        )

    def test_reject_insufficient_break(self):
        timetable = [
            self.create_session("Mathematics", "09:00", "10:00"),
            self.create_session("Biology", "10:05", "11:05")
        ]

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertTrue(
            any("Insufficient break" in error for error in errors)
        )

    def test_accept_valid_sessions(self):
        timetable = [
            self.create_session("Mathematics", "09:00", "10:00"),
            self.create_session("Biology", "10:15", "11:15")
        ]

        errors = validate_schedule(
            timetable,
            self.availability
        )

        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()