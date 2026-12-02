
import csv
import os

# Data folder location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "data")

# CSV file paths
STUDENTS_FILE = os.path.join(DATA_FOLDER, "students.csv")
ASSIGNMENTS_FILE = os.path.join(DATA_FOLDER, "assignments.csv")
ATTENDANCE_FILE = os.path.join(DATA_FOLDER, "attendance.csv")
MARKS_FILE = os.path.join(DATA_FOLDER, "marks.csv")


def create_files():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    files = {
        STUDENTS_FILE: ["name", "roll_no", "semester"],
        ASSIGNMENTS_FILE: [
            "roll_no", "subject", "title", "deadline", "status"
        ],
        ATTENDANCE_FILE: [
            "roll_no", "subject", "total", "attended", "percentage"
        ],
        MARKS_FILE: ["roll_no", "subject", "marks"]
    }

    for filename, headers in files.items():
        if not os.path.exists(filename) or os.path.getsize(filename) == 0:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(headers)


def save_data(students):
    create_files()

    with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "roll_no", "semester"])

        for student in students:
            writer.writerow([
                student["name"],
                student["roll_no"],
                student["semester"]
            ])

    with open(ASSIGNMENTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "roll_no", "subject", "title", "deadline", "status"
        ])

        for student in students:
            for assignment in student.get("assignments", []):
                writer.writerow([
                    student["roll_no"],
                    assignment["subject"],
                    assignment["title"],
                    assignment["deadline"],
                    assignment["status"]
                ])

    with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "roll_no", "subject", "total", "attended", "percentage"
        ])

        for student in students:
            for record in student.get("attendance", []):
                writer.writerow([
                    student["roll_no"],
                    record["subject"],
                    record["total"],
                    record["attended"],
                    record["percentage"]
                ])

    with open(MARKS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["roll_no", "subject", "marks"])

        for student in students:
            for record in student.get("marks", []):
                writer.writerow([
                    student["roll_no"],
                    record["subject"],
                    record["marks"]
                ])


def load_data():
    create_files()

    students = []

    with open(STUDENTS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append({
                "name": row["name"],
                "roll_no": row["roll_no"],
                "semester": row["semester"],
                "assignments": [],
                "attendance": [],
                "marks": []
            })

    def find_student(roll_no):
        for student in students:
            if student["roll_no"] == str(roll_no):
                return student
        return None

    with open(ASSIGNMENTS_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            student = find_student(row["roll_no"])

            if student:
                student["assignments"].append({
                    "subject": row["subject"],
                    "title": row["title"],
                    "deadline": row["deadline"],
                    "status": row["status"]
                })

    with open(ATTENDANCE_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            student = find_student(row["roll_no"])

            if student:
                student["attendance"].append({
                    "subject": row["subject"],
                    "total": int(row["total"]),
                    "attended": int(row["attended"]),
                    "percentage": float(row["percentage"])
                })

    with open(MARKS_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            student = find_student(row["roll_no"])

            if student:
                student["marks"].append({
                    "subject": row["subject"],
                    "marks": float(row["marks"])
                })

    return students
