"""
EmployeeShift model  ->  table: employee_shifts
Which employee works in which shift.
"""
from models.base import db, BaseModel


class EmployeeShift(BaseModel):
    __tablename__ = "employee_shifts"
    __label__ = "Employee Shifts"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    shift_id = db.Column(db.Integer, db.ForeignKey("shifts.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="employee_shifts")  # many-to-one
    shift = db.relationship("Shift", back_populates="employee_shifts")  # many-to-one

    def __str__(self):
        return f"{self.employee} - {self.shift}"
