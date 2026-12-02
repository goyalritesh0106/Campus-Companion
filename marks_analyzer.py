
from file_handler import save_data


def marks_analyzer(student, students):
    while True:
        print("\n--- MARKS ANALYZER ---")
        print("1. Add Marks")
        print("2. View Marks")
        print("3. Performance Analysis")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_marks(student, students)

        elif choice == "2":
            view_marks(student)

        elif choice == "3":
            performance_analysis(student)

        elif choice == "4":
            break

        else:
            print("Invalid choice.")


def add_marks(student, students):
    print("\n--- ADD MARKS ---")

    subject = input("Enter subject: ").strip()

    if not subject:
        print("Subject is required.")
        return

    try:
        marks = float(input("Enter marks out of 100: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Please enter valid marks.")
        return

    record = {
        "subject": subject,
        "marks": marks
    }

    student["marks"].append(record)
    save_data(students)

    print("Marks added successfully!")


def view_marks(student):
    print("\n--- MARKS REPORT ---")

    records = student.get("marks", [])

    if not records:
        print("No marks available.")
        return

    for record in records:
        print(
            f"Subject: {record['subject']} | "
            f"Marks: {record['marks']}"
        )


def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def performance_analysis(student):
    print("\n--- PERFORMANCE ANALYSIS ---")

    records = student.get("marks", [])

    if not records:
        print("No marks available for analysis.")
        return

    marks = [float(record["marks"]) for record in records]

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Total Marks: {total}")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Marks: {highest}")
    print(f"Lowest Marks: {lowest}")
    print(f"Grade: {get_grade(average)}")
