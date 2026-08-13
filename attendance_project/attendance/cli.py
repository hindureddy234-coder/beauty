from datetime import date
from typing import Optional

from attendance.manager import AttendanceManager


def _prompt(message: str) -> str:
    return input(message).strip()


def _read_date(prompt_text: str) -> str:
    user_input = _prompt(prompt_text)
    if not user_input:
        return date.today().isoformat()
    return user_input


def _yes_no(message: str) -> bool:
    answer = _prompt(message + " (y/n): ").lower()
    return answer.startswith("y")


def run_cli() -> None:
    manager = AttendanceManager()

    while True:
        print("\nStudent Attendance Manager")
        print("1. Add student")
        print("2. Mark attendance")
        print("3. Show student report")
        print("4. List students")
        print("5. List attendance dates")
        print("6. Exit")

        choice = _prompt("Choose an option: ")

        if choice == "1":
            student_id = _prompt("Student ID: ")
            name = _prompt("Student name: ")
            if not student_id or not name:
                print("Student ID and name are required.")
                continue

            added = manager.add_student(student_id, name)
            if added:
                print(f"Student '{name}' added.")
            else:
                print("A student with that ID already exists.")

        elif choice == "2":
            student_id = _prompt("Student ID: ")
            if student_id not in manager.students:
                print("Student not found. Add the student first.")
                continue

            attendance_date = _read_date("Attendance date (YYYY-MM-DD, enter for today): ")
            present = _yes_no("Present?")
            manager.mark_attendance(student_id, attendance_date, present)
            print(f"Marked {'present' if present else 'absent'} for {manager.students[student_id].name} on {attendance_date}.")

        elif choice == "3":
            student_id = _prompt("Student ID: ")
            report = manager.get_student_report(student_id)
            if report is None:
                print("Student not found.")
                continue

            print(f"\nReport for {report['name']} ({report['student_id']}):")
            print(f"Present days: {report['present']}")
            print(f"Total days recorded: {report['total']}")
            print(f"Attendance rate: {report['attendance_rate']}%")

        elif choice == "4":
            students = manager.list_students()
            if not students:
                print("No students registered yet.")
                continue

            print("Registered students:")
            for student in students:
                print(f"- {student.student_id}: {student.name}")

        elif choice == "5":
            dates = manager.list_attendance_dates()
            if not dates:
                print("No attendance dates recorded yet.")
                continue

            print("Attendance dates:")
            for attendance_date in dates:
                print(f"- {attendance_date}")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 6.")
