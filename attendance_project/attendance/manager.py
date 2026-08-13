from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional


@dataclass
class Student:
    student_id: str
    name: str


@dataclass
class AttendanceManager:
    students: Dict[str, Student] = field(default_factory=dict)
    records: Dict[str, Dict[str, bool]] = field(default_factory=dict)

    def add_student(self, student_id: str, name: str) -> bool:
        if student_id in self.students:
            return False

        self.students[student_id] = Student(student_id=student_id, name=name)
        return True

    def mark_attendance(self, student_id: str, attendance_date: str, present: bool) -> bool:
        if student_id not in self.students:
            return False

        self.records.setdefault(attendance_date, {})[student_id] = present
        return True

    def get_attendance_for_date(self, attendance_date: str) -> Dict[str, bool]:
        return self.records.get(attendance_date, {})

    def get_student_report(self, student_id: str) -> Optional[Dict[str, int]]:
        if student_id not in self.students:
            return None

        total_days = 0
        present_days = 0

        for attendance_date, daily_records in self.records.items():
            if student_id in daily_records:
                total_days += 1
                if daily_records[student_id]:
                    present_days += 1

        return {
            "student_id": student_id,
            "name": self.students[student_id].name,
            "present": present_days,
            "total": total_days,
            "attendance_rate": round((present_days / total_days) * 100, 1) if total_days else 0.0,
        }

    def list_students(self) -> List[Student]:
        return list(self.students.values())

    def list_attendance_dates(self) -> List[str]:
        return sorted(self.records.keys())
