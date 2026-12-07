import csv
from pathlib import Path


PRIORITY_WEIGHTS = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}


def load_missed_goals(file_path=None):
    """Load missed study hours from a CSV file."""

    if file_path is None:
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "missed_goals.csv"
        )

    missed_goals = {}

    with open(file_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        required_columns = {"subject_id", "missed_hours"}

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Missed goals CSV has missing columns.")

        for row in reader:

            subject_id = row["subject_id"].strip()

            try:
                missed_hours = float(row["missed_hours"])

            except ValueError:
                raise ValueError(
                    f"Invalid missed hours for subject {subject_id}."
                )

            if not subject_id:
                raise ValueError("Subject ID cannot be empty.")

            if missed_hours < 0:
                raise ValueError("Missed hours cannot be negative.")

            if subject_id in missed_goals:
                raise ValueError(
                    f"Duplicate missed goal entry: {subject_id}"
                )

            missed_goals[subject_id] = missed_hours

    return missed_goals


def calculate_priority_score(subject, missed_hours=0):
    """Calculate adaptive priority using subject performance."""

    priority_weight = PRIORITY_WEIGHTS[subject["priority"]]

    confidence_adjustment = 5 - subject["confidence_score"]

    missed_goal_adjustment = min(missed_hours * 2, 6)

    return (
        priority_weight
        + confidence_adjustment
        + missed_goal_adjustment
    )


def rank_subjects(subjects, missed_goals=None):
    """Rank subjects using priority, confidence and missed goals."""

    if missed_goals is None:
        missed_goals = {}

    ranked_subjects = []

    for subject in subjects:

        subject_id = subject["subject_id"]

        missed_hours = missed_goals.get(subject_id, 0)

        score = calculate_priority_score(
            subject, missed_hours
        )

        ranked_subjects.append({
            **subject,
            "missed_hours": missed_hours,
            "priority_score": score
        })

    ranked_subjects.sort(
        key=lambda subject: (
            -subject["priority_score"],
            -subject["weekly_hours"],
            subject["subject_name"]
        )
    )

    return ranked_subjects


def display_rankings(ranked_subjects):
    """Display adaptive subject priority rankings."""

    print("\nADAPTIVE SUBJECT PRIORITY RANKINGS")
    print("-" * 75)

    for position, subject in enumerate(ranked_subjects, start=1):

        print(
            f"{position}. {subject['subject_name']:<20} "
            f"Score: {subject['priority_score']:<5} "
            f"Missed hours: {subject['missed_hours']}"
        )


if __name__ == "__main__":

    from subjects import load_subjects

    try:
        subjects = load_subjects()
        missed_goals = load_missed_goals()

        rankings = rank_subjects(subjects, missed_goals)

        display_rankings(rankings)

    except (ValueError, OSError) as error:
        print(f"Error: {error}")