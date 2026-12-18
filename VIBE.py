#Jasmine Richards
#CIS261
#WK10 VIBE Coding

FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(filename=FILE_NAME):
    """Load student records, skipping rows that cannot be read."""
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    student = {
                        "name": fields[0],
                        "id": fields[1],
                        "test1": float(fields[2]),
                        "test2": float(fields[3]),
                        "test3": float(fields[4]),
                        "average": float(fields[5]),
                        "grade": fields[6],
                    }
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                students.append(student)
    except FileNotFoundError:
        print(f"No saved records found. A new {filename} file will be created.")
    except OSError as error:
        print(f"Could not load {filename}: {error}")
    return students


def save_students(students, filename=FILE_NAME):
    """Save all student records in pipe-delimited format."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save {filename}: {error}")
    else:
        print(f"Student records saved to {filename}.")


def prompt_for_text(prompt):
    """Get nonempty text that will fit safely in the file format."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be blank.")
        elif "|" in value or "\n" in value:
            print("Please do not use the | character in this field.")
        else:
            return value


def prompt_for_score(test_number):
    """Get a valid test score between 0 and 100."""
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= score <= 100:
            return score
        print("Scores must be between 0 and 100.")


def add_student(students):
    """Prompt for a student and append the calculated record."""
    name = prompt_for_text("Enter student name: ")
    student_id = prompt_for_text("Enter student ID: ")
    test1 = prompt_for_score(1)
    test2 = prompt_for_score(2)
    test3 = prompt_for_score(3)
    average = calculate_average(test1, test2, test3)
    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }
    students.append(student)
    print(f"Added {name}: average {average:.2f}, grade {student['grade']}.")


def display_students(students):
    """Print all student records in a formatted table."""
    if not students:
        print("There are no student records to display.")
        return

    headers = ("Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade")
    rows = [
        (
            student["name"],
            student["id"],
            f"{student['test1']:.2f}",
            f"{student['test2']:.2f}",
            f"{student['test3']:.2f}",
            f"{student['average']:.2f}",
            student["grade"],
        )
        for student in students
    ]
    widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]
    print(" | ".join(header.ljust(widths[index]) for index, header in enumerate(headers)))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(value.ljust(widths[index]) for index, value in enumerate(row)))


def display_class_statistics(students):
    """Print the highest, lowest, and overall class averages."""
    if not students:
        print("Class statistics are unavailable because there are no records.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['name']} - {highest['average']:.2f}")
    print(f"Lowest average:  {lowest['name']} - {lowest['average']:.2f}")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    """Search for students by exact name, ignoring letter case."""
    if not students:
        print("There are no student records to search.")
        return

    name = prompt_for_text("Enter the student name to search for: ")
    matches = [
        student for student in students
        if student["name"].casefold() == name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student named {name} was found.")


def main():
    students = load_students()
    print("\nStudent Grade Calculator")

    while True:
        print("\n1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or press ESC)")
        choice = input("Choose 1-5, or press ESC to save and exit: ").strip()

        if choice in ("5", "\x1b", "ESC", "esc"):
            save_students(students)
            print("Goodbye.")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_class_statistics(students)
        else:
            print("Please choose 1, 2, 3, 4, 5, or press ESC to exit.")


if __name__ == "__main__":
    main()
