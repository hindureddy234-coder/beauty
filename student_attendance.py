import csv
import datetime
import os
from typing import Dict, List, Optional

ATTENDANCE_FILE = "attendance.csv"


def ensure_file_exists() -> None:
    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["date", "student_id", "student_name", "status"])


def add_student(student_id: str, student_name: str) -> None:
    ensure_file_exists()
    today = datetime.date.today().isoformat()
    # Add a new student entry for today with no status to allow attendance later.
    with open(ATTENDANCE_FILE, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([today, student_id, student_name, "not marked"])


def mark_attendance(student_id: str, date: str, status: str) -> bool:
    ensure_file_exists()
    rows: List[List[str]] = []
    updated = False

    with open(ATTENDANCE_FILE, "r", newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        rows = list(reader)

    for row in rows:
        if len(row) >= 4 and row[0] == date and row[1] == student_id:
            row[3] = status
            updated = True

    if updated:
        with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerows(rows)
    return updated


def get_report(date: Optional[str] = None) -> List[Dict[str, str]]:
    ensure_file_exists()
    if date is None:
        date = datetime.date.today().isoformat()

    report: List[Dict[str, str]] = []
    with open(ATTENDANCE_FILE, "r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row["date"] == date:
                report.append(row)
    return report


def print_report(date: Optional[str] = None) -> None:
    report = get_report(date)
    if not report:
        print("No attendance records found for this date.")
        return

    print("Attendance report for", date or datetime.date.today().isoformat())
    print("Student ID | Student Name | Status")
    print("-" * 40)
    for row in report:
        print(f"{row['student_id']} | {row['student_name']} | {row['status']}")


def prompt_date() -> str:
    date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date_str:
        return datetime.date.today().isoformat()
    try:
        datetime.date.fromisoformat(date_str)
        return date_str
    except ValueError:
        print("Invalid date format. Using today instead.")
        return datetime.date.today().isoformat()


def main() -> None:
    while True:
        print("\nStudent Attendance Manager")
        print("1. Add student")
        print("2. Mark attendance")
        print("3. Show attendance report")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            student_name = input("Student name: ").strip()
            if student_id and student_name:
                add_student(student_id, student_name)
                print("Student added.")
            else:
                print("ID and name are required.")

        elif choice == "2":
            date = prompt_date()
            student_id = input("Student ID: ").strip()
            status = input("Status (present/absent): ").strip().lower()
            if status not in {"present", "absent"}:
                print("Invalid status. Use present or absent.")
                continue
            if mark_attendance(student_id, date, status):
                print("Attendance updated.")
            else:
                print("Record not found for this student and date.")

        elif choice == "3":
            date = prompt_date()
            print_report(date)

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
