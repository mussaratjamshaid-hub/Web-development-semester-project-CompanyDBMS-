"""
TimeSheet model  ->  table: time_sheets
Hours worked by an employee on a task.
"""
from models.base import db, BaseModel


class TimeSheet(BaseModel):
    __tablename__ = "time_sheets"
    __label__ = "Time Sheets"  # friendly name shown on web pages
    __group__ = "Projects"  # sidebar group

    # ---------- Columns ----------
    work_date = db.Column(db.Date, nullable=False)
    hours = db.Column(db.Float, nullable=False, info={'min': 0.5, 'max': 24})
    notes = db.Column(db.String(255), nullable=True)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey("tasks.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="time_sheets")  # many-to-one
    task = db.relationship("Task", back_populates="time_sheets")  # many-to-one

    def __str__(self):
        return f"{self.employee} - {self.hours}h"
