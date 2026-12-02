
from file_handler import create_files, load_data, save_data

from student_management import (
    add_student,
    view_students,
    select_student
)

from assignment_tracker import assignment_tracker
from attendance import attendance_analyzer
from marks_analyzer import marks_analyzer, get_grade


# Display complete summary of one student
def student_summary(student):

    print("\n========== STUDENT SUMMARY ==========")

    print("Name:", student["name"])
    print("Roll Number:", student["roll_no"])
    print("Semester:", student["semester"])

    # Assignment summary
    assignments = student["assignments"]

    completed = sum(
        1 for a in assignments if a["status"] == "Completed"
    )

    pending = len(assignments) - completed

    print("\n--- Assignment Summary ---")
    print("Total Assignments:", len(assignments))
    print("Completed:", completed)
    print("Pending:", pending)

    # Attendance summary
    print("\n--- Attendance Summary ---")

    if student["attendance"]:
        for record in student["attendance"]:
            print(
                record["subject"],
                "-",
                round(record["percentage"], 2),
                "%"
            )
    else:
        print("No attendance records available.")

    # Marks summary
    print("\n--- Academic Performance ---")

    if student["marks"]:
        marks_list = [m["marks"] for m in student["marks"]]

        average = sum(marks_list) / len(marks_list)

        print("Average Marks:", round(average, 2))
        print("Grade:", get_grade(average))

    else:
        print("No marks records available.")

    print("=====================================")


# Dashboard for selected student
def student_dashboard(student, students):

    while True:

        print("\n========== STUDENT DASHBOARD ==========")
        print("Welcome,", student["name"])

        print("1. Assignment Tracker")
        print("2. Attendance Analyzer")
        print("3. Marks Analyzer")
        print("4. Student Summary")
        print("5. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            assignment_tracker(student, students)

        elif choice == "2":
            attendance_analyzer(student, students)

        elif choice == "3":
            marks_analyzer(student, students)

        elif choice == "4":
            student_summary(student)

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please try again.")


# Main program
def main():

    # Create CSV files if they do not exist
    create_files()

    # Load previously saved student data
    students = load_data()

    print("\n======================================")
    print("       CAMPUS COMPANION")
    print(" Student Utility & Academic Planner")
    print("======================================")

    print("Students loaded:", len(students))

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Select Student")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            add_student(students)
            save_data(students)

        elif choice == "2":

            view_students(students)

        elif choice == "3":

            student = select_student(students)

            if student is not None:
                student_dashboard(student, students)

        elif choice == "4":

            save_data(students)

            print("\nThank you for using Campus Companion!")
            print("Your data has been saved successfully.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


# Start the program
if __name__ == "__main__":
    main()
