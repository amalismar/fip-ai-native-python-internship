import csv
from pathlib import Path
from datetime import datetime


DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def parse_time(time_string):
    """Convert a time string into a Python time object."""

    try:
        return datetime.strptime(time_string, "%H:%M").time()

    except ValueError:
        raise ValueError(
            f"Invalid time format: {time_string}. Use HH:MM."
        )


def load_availability(file_path=None):
    """Read and validate student availability from a CSV file."""

    if file_path is None:
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "availability.csv"
        )

    availability = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        required_columns = {"day", "start_time", "end_time"}

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Availability CSV has missing columns.")

        for row in reader:

            day = row["day"].strip().capitalize()

            if day not in DAYS:
                raise ValueError(f"Invalid day: {day}")

            start_time = parse_time(row["start_time"].strip())
            end_time = parse_time(row["end_time"].strip())

            if start_time >= end_time:
                raise ValueError(
                    f"Invalid availability period on {day}: "
                    "End time must be later than start time."
                )

            availability.append({
                "day": day,
                "start_time": start_time,
                "end_time": end_time
            })

    validate_overlaps(availability)

    return availability


def validate_overlaps(availability):
    """Check whether availability periods overlap on the same day."""

    for day in DAYS:

        daily_periods = [
            item for item in availability
            if item["day"] == day
        ]

        daily_periods.sort(key=lambda item: item["start_time"])

        for index in range(len(daily_periods) - 1):

            current = daily_periods[index]
            following = daily_periods[index + 1]

            if following["start_time"] < current["end_time"]:

                raise ValueError(
                    f"Overlapping availability periods detected on {day}."
                )


def display_availability(availability):
    """Display the student's available study periods."""

    print("\nSTUDENT AVAILABILITY")
    print("-" * 40)

    for item in availability:

        print(
            f"{item['day']}: "
            f"{item['start_time'].strftime('%H:%M')} - "
            f"{item['end_time'].strftime('%H:%M')}"
        )


if __name__ == "__main__":

    try:
        student_availability = load_availability()

        display_availability(student_availability)

        print("\nAvailability loaded successfully!")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")