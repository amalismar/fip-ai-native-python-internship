import csv
from pathlib import Path


def export_timetable(timetable, remaining_hours, file_path=None):
    """Export the generated timetable and unallocated hours to CSV."""

    if file_path is None:
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "generated_timetable.csv"
        )

    file_path = Path(file_path)

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Day",
            "Start Time",
            "End Time",
            "Subject"
        ])

        for session in timetable:

            writer.writerow([
                session["day"],
                session["start_time"].strftime("%H:%M"),
                session["end_time"].strftime("%H:%M"),
                session["subject_name"]
            ])

        writer.writerow([])
        writer.writerow(["UNALLOCATED STUDY HOURS"])
        writer.writerow(["Subject ID", "Remaining Hours"])

        for subject_id, hours in remaining_hours.items():

            if hours > 0:
                writer.writerow([subject_id, hours])

    print(f"\nTimetable exported successfully to: {file_path}")