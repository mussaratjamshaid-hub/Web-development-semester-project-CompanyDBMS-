"""
Attendance model  ->  table: attendances
Daily attendance of employees.
"""
from models.base import db, BaseModel


class Attendance(BaseModel):
    __tablename__ = "attendances"
    __label__ = "Attendance"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    attendance_date = db.Column(db.Date, nullable=False)
    check_in = db.Column(db.Time, nullable=True)
    check_out = db.Column(db.Time, nullable=True)
    status = db.Column(db.String(20), nullable=False, default='Present', info={'choices': ['Present', 'Absent', 'Late', 'Half Day']})

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="attendances")  # many-to-one

    def __str__(self):
        return f"{self.employee} - {self.attendance_date}"
