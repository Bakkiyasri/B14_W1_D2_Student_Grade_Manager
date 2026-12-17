"""
Student Grade Manager - Stores student marks, calculates grades, and displays a formatted summary report.
"""

"""Prompt until a non-empty student name is entered."""


def get_valid_name() -> str:
    while True:
        name = input("Enter student name: ").strip()

        if not name:
            print("Invalid input: Name cannot be empty. Please try again.")
            continue

        if not all(char.isalpha() or char.isspace() for char in name):
            print(
                "Invalid input: Use letters and spaces only (no numbers or special characters)."
            )
            continue

        return name


"""Prompt until a valid numeric mark between 0 and 100 is entered."""


def get_valid_mark() -> float:
    while True:
        mark_float = input("Enter mark (0 - 100): ").strip()
        if not mark_float:
            print("Invalid input: Mark cannot be blank.")
            continue

        try:
            mark = float(mark_float)
        except Exception as e:
            print(f"Invalid input: {e}")
            continue

        if 0 <= mark <= 100:
            return mark
        else:
            print("Invalid input: Mark must be between 0 and 100.")


"""Return the letter grade for a validated mark between 0 and 100"""


def get_grade(mark: float) -> str:  # ->str means the return type is string
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


"""Collect validated details for one student and append to the list."""


def add_student(students: list[dict]) -> None:
    name = get_valid_name()
    mark = get_valid_mark()
    grade = get_grade(mark)

    students.append(
        {
            "name": name,
            "mark": mark,
            "grade": grade,
        }
    )
    name = name.upper()
    print(f"\tAdded Student profile for: {name} (Mark: {mark:g}, Grade: {grade}).\n")


"""Print an aligned table of all students along with class statistics."""


def show_results(students: list[dict]) -> None:
    if not students:
        print("\nNo student records found. Add a student first.\n")
        return

    # Dynamic name column width so long names don't break alignment
    name_width = max(len("Name"), max(len(s["name"]) for s in students)) + 2

    print("\n" + "-" * (name_width + 16))
    print(f"{'Name':<{name_width}} {'Mark':^6}   {'Grade':^5}")
    print("-" * (name_width + 16))

    for student in students:
        print(
            f"{student['name'].upper():<{name_width}} {student['mark']:^6.2f}   {student['grade']:^5}"
        )

    print("-" * (name_width + 16))

    marks = [s["mark"] for s in students]
    average_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    print(
        f"Average: {average_mark:.2f}   Highest: {highest_mark:.2f}   Lowest: {lowest_mark:.2f}\n"
    )


def main() -> None:
    """Run the interactive terminal menu loop."""
    # A list of dictionaries allows multiple students with the exact same name
    students: list[dict] = []

    print("*** Student Grade Manager ***")

    while True:
        print("Menu:")
        print("================")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_results(students)
        elif choice == "3":
            print("***Exiting Grade Manager. Goodbye!***")
            break
        else:
            print("Invalid choice: Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
