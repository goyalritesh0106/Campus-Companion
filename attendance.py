
from file_handler import save_data


def attendance_analyzer(student, students):
    while True:
        print("\n--- ATTENDANCE ANALYZER ---")
        print("1. Add Attendance")
        print("2. View Attendance")
        print("3. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_attendance(student, students)

        elif choice == "2":
            view_attendance(student)

        elif choice == "3":
            break

        else:
            print("Invalid choice.")


def add_attendance(student, students):
    print("\n--- ADD ATTENDANCE ---")

    subject = input("Enter subject: ").strip()

    if not subject:
        print("Subject is required.")
        return

    try:
        total = int(input("Enter total classes: "))
        attended = int(input("Enter classes attended: "))

        if total <= 0 or attended < 0 or attended > total:
            print("Invalid attendance details.")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    percentage = round((attended / total) * 100, 2)

    record = {
        "subject": subject,
        "total": total,
        "attended": attended,
        "percentage": percentage
    }

    student["attendance"].append(record)
    save_data(students)

    print("Attendance recorded successfully!")
    print(f"Attendance Percentage: {percentage}%")

    if percentage < 75:
        print("Warning: Attendance is below 75%!")
    else:
        print("Attendance is satisfactory.")


def view_attendance(student):
    print("\n--- ATTENDANCE REPORT ---")

    records = student.get("attendance", [])

    if not records:
        print("No attendance records found.")
        return

    for record in records:
        print(
            f"Subject: {record['subject']} | "
            f"Total Classes: {record['total']} | "
            f"Attended: {record['attended']} | "
            f"Percentage: {record['percentage']}%"
        )

        if record["percentage"] < 75:
            print("Warning: Attendance is below 75%!")
