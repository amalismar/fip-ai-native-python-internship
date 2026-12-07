import csv
from pathlib import Path


VALID_PRIORITIES = ["High", "Medium", "Low"]


def load_subjects(file_path=None):
    """Read and validate subjects from a CSV file."""

    if file_path is None:
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "subjects.csv"
        )

    subjects = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        required_columns = {
            "subject_id",
            "subject_name",
            "priority",
            "weekly_hours",
            "confidence_score"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Subjects CSV has missing columns.")

        for row in reader:

            subject_id = row["subject_id"].strip()
            subject_name = row["subject_name"].strip()
            priority = row["priority"].strip().capitalize()

            try:
                weekly_hours = float(row["weekly_hours"])
                confidence_score = int(row["confidence_score"])

            except ValueError:
                raise ValueError(
                    f"Invalid numeric values for {subject_name}."
                )

            if not subject_id:
                raise ValueError("Subject ID cannot be empty.")

            if not subject_name:
                raise ValueError("Subject name cannot be empty.")

            if priority not in VALID_PRIORITIES:
                raise ValueError(
                    f"Invalid priority for {subject_name}: {priority}"
                )

            if weekly_hours <= 0:
                raise ValueError(
                    f"Weekly hours for {subject_name} must be positive."
                )

            if not 1 <= confidence_score <= 5:
                raise ValueError(
                    f"Confidence score for {subject_name} "
                    "must be between 1 and 5."
                )

            subjects.append({
                "subject_id": subject_id,
                "subject_name": subject_name,
                "priority": priority,
                "weekly_hours": weekly_hours,
                "confidence_score": confidence_score
            })

    validate_unique_subjects(subjects)

    return subjects


def validate_unique_subjects(subjects):
    """Ensure subject IDs and names are unique."""

    subject_ids = [subject["subject_id"] for subject in subjects]

    subject_names = [
        subject["subject_name"].casefold()
        for subject in subjects
    ]

    if len(subject_ids) != len(set(subject_ids)):
        raise ValueError("Duplicate subject IDs detected.")

    if len(subject_names) != len(set(subject_names)):
        raise ValueError("Duplicate subject names detected.")


def calculate_total_hours(subjects):
    """Calculate the total weekly study hours required."""

    return sum(
        subject["weekly_hours"]
        for subject in subjects
    )


def display_subjects(subjects):
    """Display the student's subjects and their requirements."""

    print("\nREGISTERED SUBJECTS")
    print("-" * 65)

    for subject in subjects:

        print(
            f"{subject['subject_name']:<20} "
            f"Priority: {subject['priority']:<7} "
            f"Hours: {subject['weekly_hours']:<5} "
            f"Confidence: {subject['confidence_score']}/5"
        )

    print("-" * 65)

    print(
        f"Total weekly study hours: "
        f"{calculate_total_hours(subjects)} hours"
    )


if __name__ == "__main__":

    try:
        student_subjects = load_subjects()

        display_subjects(student_subjects)

        print("\nSubjects loaded successfully!")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")