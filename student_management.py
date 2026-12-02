
def add_student(students):
    print("\n--- ADD NEW STUDENT ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    semester = input("Enter semester: ").strip()

    if not name or not roll_no or not semester:
        print("All fields are required.")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student with this roll number already exists.")
            return

    student = {
        "name": name,
        "roll_no": roll_no,
        "semester": semester,
        "assignments": [],
        "attendance": [],
        "marks": []
    }

    students.append(student)
    print("Student added successfully!")


def view_students(students):
    print("\n--- REGISTERED STUDENTS ---")

    if not students:
        print("No students registered.")
        return

    for student in students:
        print(
            f"Name: {student['name']} | "
            f"Roll No: {student['roll_no']} | "
            f"Semester: {student['semester']}"
        )


def select_student(students):
    if not students:
        print("No students available.")
        return None

    roll_no = input("Enter student roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student selected:", student["name"])
            return student

    print("Student not found.")
    return None
