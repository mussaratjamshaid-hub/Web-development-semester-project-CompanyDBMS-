"""
LeaveRequest model  ->  table: leave_requests
Leave applications of employees.
"""
from models.base import db, BaseModel
from models.leave_type import LeaveType


class LeaveRequest(BaseModel):
    __tablename__ = "leave_requests"
    __label__ = "Leave Requests"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Pending', info={'choices': ['Pending', 'Approved', 'Rejected']})

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    leave_type_id = db.Column(db.Integer, db.ForeignKey("leave_types.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="leave_requests")  # many-to-one
    leave_type = db.relationship("LeaveType", back_populates="leave_requests")  # many-to-one

    @classmethod
    def extra_validation(cls, data, record=None):
        """Business rule: leave days must not be more than the leave type allows."""
        errors = {}
        leave_type = db.session.get(LeaveType, data["leave_type_id"])
        if leave_type and data["start_date"] and data["end_date"]:
            days = (data["end_date"] - data["start_date"]).days + 1
            if days > leave_type.max_days:
                errors["end_date"] = f"{leave_type.name} allows maximum {leave_type.max_days} days (you asked {days})."
        return errors

    def __str__(self):
        return f"{self.employee} ({self.start_date} to {self.end_date})"
