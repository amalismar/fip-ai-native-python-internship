from availability import load_availability, display_availability
from subjects import load_subjects, display_subjects 
from priorities import (
    load_missed_goals,
    rank_subjects,
    display_rankings)
from scheduler import (
    generate_schedule,
    validate_schedule,
    display_schedule
)
from export import export_timetable


def generate_and_export_timetable():
    """Generate, validate, display and export the timetable."""

    availability = load_availability()
    subjects = load_subjects()
    missed_goals = load_missed_goals()

    timetable, remaining_hours = generate_schedule(
        availability,
        subjects,
        missed_goals
    )

    validation_errors = validate_schedule(
        timetable,
        availability
    )

    if validation_errors:
        print("\nSchedule contains conflicts.")

        for error in validation_errors:
            print(f"- {error}")

        return

    print("\nSchedule passed all constraint checks.")

    display_schedule(timetable, remaining_hours)

    export_timetable(timetable, remaining_hours)


def main():
    """Run the Study Schedule Optimizer CLI."""

    print("\n" + "=" * 45)
    print("       STUDY SCHEDULE OPTIMIZER")
    print("=" * 45)

    print("\nWelcome! Let's organise your study week.")

    while True:

        print("\nMAIN MENU")
        print("-" * 35)
        print("1. View registered subjects")
        print("2. View study availability")
        print("3. Generate study timetable")
        print("4. View adaptive priority rankings")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        try:

            if choice == "1":

                subjects = load_subjects()
                display_subjects(subjects)

            elif choice == "2":

                availability = load_availability()
                display_availability(availability)

            elif choice == "3":

                generate_and_export_timetable()

            elif choice == "4":

                subjects = load_subjects()
                missed_goals = load_missed_goals()

                rankings = rank_subjects(
                    subjects,
                    missed_goals
                )

                display_rankings(rankings)

            elif choice == "5":

                print("\nThank you for using Study Schedule Optimizer!")
                print("Goodbye!")
                break

            else:

                print("\nInvalid choice. Please enter a number between 1 and 5.")

        except (ValueError, OSError, KeyError) as error:

            print(f"\nError: {error}")

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()