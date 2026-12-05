"""Internship Management System"""


class Intern:
    """The individual intern"""

    def __init__(self, name, email, department, duration):

        if not name.strip():
            raise ValueError("Intern name must be included")

        if "@" not in email or "." not in email:
            raise ValueError("Please input a valid email address")

        if not department.strip():
            raise ValueError("Department must be provided")

        if not isinstance(duration, int) or duration <= 0:
            raise ValueError("Duration must be a positive whole number")

        # Attributes
        self.name = name.strip().title()
        self.email = email.strip().lower()
        self.department = department.strip().title()
        self.duration = duration

    # METHODS

    def display_details(self):
        """Display the intern's information"""

        print("\n--- Intern Details ---")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Department: {self.department}")
        print(f"Duration: {self.duration} months")

    def update_duration(self, new_duration):
        """Update the duration of the internship"""

        if not isinstance(new_duration, int) or new_duration <= 0:
            raise ValueError("Duration must be a positive whole number")

        self.duration = new_duration

        print(
            f"Internship duration updated to {self.duration} "
            f"months for {self.name} successfully."
        )


class Internship:
    """The internship programme"""

    def __init__(self, company_name, role, department):

        if not company_name.strip():
            raise ValueError("Company name must be included")

        if not role.strip():
            raise ValueError("Role must be provided")

        if not department.strip():
            raise ValueError("Department must be provided")

        # Attributes
        self.company_name = company_name.strip().title()
        self.role = role.strip().title()
        self.department = department.strip().title()
        self._interns = []

    # METHOD TO ADD A NEW INTERN

    def add_intern(self, intern):
        """Add a new intern"""

        if not isinstance(intern, Intern):
            raise TypeError("Only Intern objects can be added.")

        if intern.department != self.department:
            raise ValueError(
                "Intern department must match the programme department"
            )

        if any(existing.email == intern.email for existing in self._interns):
            print("This intern has already been added.")
            return

        self._interns.append(intern)

        print(f"{intern.name} has been added successfully!")

    # METHOD TO REMOVE AN INTERN

    def remove_intern(self, email):
        """Remove an intern using their email address"""

        for intern in self._interns:

            if intern.email == email.strip().lower():

                self._interns.remove(intern)

                print("Intern removed successfully.")
                return

        print("Intern not found.")

    # METHOD TO DISPLAY INTERNS

    def display_interns(self):
        """Display all interns in the programme"""

        print(f"\n--- {self.company_name} INTERNSHIP PROGRAMME ---")
        print(f"Role: {self.role}")
        print(f"Department: {self.department}")

        if not self._interns:
            print("No interns have been added yet.")
            return

        print(f"\nTotal interns: {len(self._interns)}")

        for intern in self._interns:

            print(
                f"{intern.name} | "
                f"{intern.email} | "
                f"{intern.duration} months"
            )


# SAMPLE OBJECTS TO TEST THE CLASSES

def main():
    """Demonstration of the internship management system"""

    # Creating an internship programme

    programme = Internship(
        "Tech Solutions",
        "Software Engineering",
        "IT"
    )

    # Creating intern objects

    intern1 = Intern(
        "Alice Johnson",
        "alice.johnson@example.com",
        "IT",
        3
    )

    intern2 = Intern(
        "Bob Smith",
        "bob.smith@example.com",
        "IT",
        6
    )

    intern3 = Intern(
        "Charlie Brown",
        "charlie.brown@example.com",
        "IT",
        9
    )

    # Adding interns to the programme

    programme.add_intern(intern1)
    programme.add_intern(intern2)
    programme.add_intern(intern3)

    # Displaying all interns

    programme.display_interns()

    # Displaying individual intern information

    intern1.display_details()

    # Updating an intern's duration

    intern1.update_duration(5)

    # Displaying the updated information

    intern1.display_details()


if __name__ == "__main__":
    main()