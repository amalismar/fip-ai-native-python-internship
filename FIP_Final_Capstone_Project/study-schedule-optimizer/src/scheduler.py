from datetime import datetime, timedelta

from availability import load_availability
from subjects import load_subjects
from priorities import rank_subjects, load_missed_goals


SESSION_MINUTES = 60
SESSION_MAX_MINUTES = 120
BREAK_MINUTES = 15


def generate_time_slots(availability):
    """Divide availability periods into possible study sessions."""

    slots = []

    for period in availability:

        current_time = datetime.combine(
            datetime.today(),
            period["start_time"]
        )

        end_time = datetime.combine(
            datetime.today(),
            period["end_time"]
        )

        while current_time + timedelta(minutes=SESSION_MINUTES) <= end_time:

            slots.append({
                "day": period["day"],
                "start_time": current_time.time(),
                "end_time": (
                    current_time + timedelta(minutes=SESSION_MINUTES)
                ).time()
            })

            current_time += timedelta(
                minutes=SESSION_MINUTES + BREAK_MINUTES
)

    return slots


def generate_schedule(availability, subjects, missed_goals=None):
    """Generate a weekly study timetable using priority rankings."""

    ranked_subjects = rank_subjects(subjects, missed_goals)

    slots = generate_time_slots(availability)

    timetable = []

    remaining_hours = {     #priority engine- creates a dictionary to track the remaining study hours for each subject based on their weekly hours
        subject["subject_id"]: subject["weekly_hours"]
        for subject in ranked_subjects
    }

    slot_index = 0  #keeps track of the current index in the slots list to ensure that study sessions are allocated in the order of available time slots

    for subject in ranked_subjects:

        subject_id = subject["subject_id"]

        while remaining_hours[subject_id] >= 1:
            if slot_index >= len(slots):
                break

            slot = slots[slot_index]

            timetable.append({
                "day": slot["day"],
                "start_time": slot["start_time"],
                "end_time": slot["end_time"],
                "subject_id": subject_id,
                "subject_name": subject["subject_name"]
            })

            remaining_hours[subject_id] -= 1
            slot_index += 1  #after allocating a session for a subject, the slot_index is incremented to move to the next available time slot for the next iteration

    timetable.sort(
        key=lambda session: (
            ["Monday", "Tuesday", "Wednesday",
             "Thursday", "Friday", "Saturday",
             "Sunday"].index(session["day"]),
            session["start_time"]
        )
    )

    return timetable, remaining_hours


def validate_schedule(timetable, availability):
    """Check whether generated sessions follow scheduling constraints."""

    errors = []

    for session in timetable:

        start = datetime.combine(
            datetime.today(), session["start_time"]
        )

        end = datetime.combine(
            datetime.today(), session["end_time"]
        )

        duration = (end - start).total_seconds() / 60

        if duration < SESSION_MINUTES or duration > SESSION_MAX_MINUTES:
            errors.append(
                f"Invalid session duration: {session['subject_name']}"
            )

        if end <= start:
            errors.append(
                f"Invalid time range: {session['subject_name']}"
            )

        matching_periods = [
            period for period in availability
            if period["day"] == session["day"]
            and period["start_time"] <= session["start_time"]
            and period["end_time"] >= session["end_time"]
        ]

        if not matching_periods:
            errors.append(
                f"Session outside availability: "
                f"{session['subject_name']} on {session['day']}"
            )

    for index, first in enumerate(timetable):

        for second in timetable[index + 1:]:

            if first["day"] != second["day"]:
                continue

            first_start = datetime.combine(
                datetime.today(), first["start_time"]
            )

            first_end = datetime.combine(
                datetime.today(), first["end_time"]
            )

            second_start = datetime.combine(
                datetime.today(), second["start_time"]
            )

            second_end = datetime.combine(
                datetime.today(), second["end_time"]
            )

            if (
                first_start < second_end
                and second_start < first_end
            ):
                errors.append(
                    f"Overlapping sessions: "
                    f"{first['subject_name']} and "
                    f"{second['subject_name']} on {first['day']}"
                )

            elif second_start >= first_end:

                gap = (
                    second_start - first_end
                ).total_seconds() / 60

                if gap < BREAK_MINUTES:
                    errors.append(
                        f"Insufficient break between "
                        f"{first['subject_name']} and "
                        f"{second['subject_name']} on {first['day']}"
                    )

            elif first_start >= second_end:

                gap = (
                    first_start - second_end
                ).total_seconds() / 60

                if gap < BREAK_MINUTES:
                    errors.append(
                        f"Insufficient break between "
                        f"{second['subject_name']} and "
                        f"{first['subject_name']} on {first['day']}"
                    )

    return errors


def display_schedule(timetable, remaining_hours):
    """Display the generated weekly timetable."""

    days = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    print("\nGENERATED STUDY TIMETABLE")
    print("=" * 55)

    for day in days:

        daily_sessions = [
            session for session in timetable
            if session["day"] == day
        ]

        if not daily_sessions:
            continue

        print(f"\n{day}")
        print("-" * 40)

        daily_sessions.sort(key=lambda item: item["start_time"])

        for session in daily_sessions:

            print(
                f"{session['start_time'].strftime('%H:%M')} - "
                f"{session['end_time'].strftime('%H:%M')} | "
                f"{session['subject_name']}"
            )

    print("\nUNALLOCATED STUDY HOURS")
    print("-" * 40)

    for subject_id, hours in remaining_hours.items():

        if hours > 0:
            print(f"Subject ID {subject_id}: {hours} hours remaining")

    if all(hours == 0 for hours in remaining_hours.values()):
        print("All requested study hours have been allocated!")


if __name__ == "__main__":

    try:
        availability = load_availability()
        subjects = load_subjects()
        missed_goals = load_missed_goals()
        timetable, remaining_hours = generate_schedule(
            availability, subjects
        )

        validation_errors = validate_schedule(
          timetable, availability
)

        if validation_errors:
          print("\nSchedule contains conflicts.")

        for error in validation_errors:
          print(f"- {error}")

        else:
          print("\nSchedule passed all constraint checks.")

        display_schedule(timetable, remaining_hours)

    except (ValueError, OSError) as error:
        print(f"Error: {error}")