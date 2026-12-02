
from file_handler import save_data


def assignment_tracker(student, students):
    while True:
        print("\n--- ASSIGNMENT TRACKER ---")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. Mark Assignment as Completed")
        print("4. View Pending Assignments")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_assignment(student, students)

        elif choice == "2":
            view_assignments(student)

        elif choice == "3":
            complete_assignment(student, students)

        elif choice == "4":
            pending_assignments(student)

        elif choice == "5":
            break

        else:
            print("Invalid choice.")


def add_assignment(student, students):
    print("\n--- ADD ASSIGNMENT ---")

    subject = input("Enter subject: ").strip()
    title = input("Enter assignment title: ").strip()
    deadline = input("Enter deadline (DD-MM-YYYY): ").strip()

    if not subject or not title or not deadline:
        print("All fields are required.")
        return

    assignment = {
        "subject": subject,
        "title": title,
        "deadline": deadline,
        "status": "Pending"
    }

    student["assignments"].append(assignment)
    save_data(students)

    print("Assignment added successfully!")


def view_assignments(student):
    print("\n--- ALL ASSIGNMENTS ---")

    assignments = student.get("assignments", [])

    if not assignments:
        print("No assignments found.")
        return

    for i, assignment in enumerate(assignments, 1):
        print(
            f"{i}. {assignment['subject']} | "
            f"{assignment['title']} | "
            f"{assignment['deadline']} | "
            f"{assignment['status']}"
        )


def complete_assignment(student, students):
    view_assignments(student)

    assignments = student.get("assignments", [])

    if not assignments:
        return

    try:
        number = int(input("Enter assignment number to complete: "))

        if 1 <= number <= len(assignments):
            assignments[number - 1]["status"] = "Completed"
            save_data(students)
            print("Assignment marked as completed!")
        else:
            print("Invalid assignment number.")

    except ValueError:
        print("Please enter a valid number.")


def pending_assignments(student):
    print("\n--- PENDING ASSIGNMENTS ---")

    pending = [
        assignment
        for assignment in student.get("assignments", [])
        if assignment["status"] == "Pending"
    ]

    if not pending:
        print("No pending assignments.")
        return

    for assignment in pending:
        print(
            assignment["subject"],
            "-",
            assignment["title"],
            "-",
            assignment["deadline"]
        )
