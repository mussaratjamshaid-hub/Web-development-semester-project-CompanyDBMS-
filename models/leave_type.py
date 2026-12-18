"""
LeaveType model  ->  table: leave_types
Types of leave (Annual, Sick ...).
"""
from models.base import db, BaseModel


class LeaveType(BaseModel):
    __tablename__ = "leave_types"
    __label__ = "Leave Types"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(50), unique=True, nullable=False)
    max_days = db.Column(db.Integer, nullable=False, info={'min': 1, 'max': 365})
    description = db.Column(db.String(200), nullable=True)

    # ---------- Relationships ----------
    leave_requests = db.relationship("LeaveRequest", back_populates="leave_type")  # one-to-many

    def __str__(self):
        return self.name
