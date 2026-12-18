"""
Shift model  ->  table: shifts
Work shifts (Morning, Evening, Night).
"""
from models.base import db, BaseModel


class Shift(BaseModel):
    __tablename__ = "shifts"
    __label__ = "Shifts"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(50), unique=True, nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)

    # ---------- Relationships ----------
    employee_shifts = db.relationship("EmployeeShift", back_populates="shift")  # one-to-many

    def __str__(self):
        return self.name
