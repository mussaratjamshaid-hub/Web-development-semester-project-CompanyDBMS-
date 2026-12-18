"""
ActivityLog model  ->  table: activity_logs
History of actions (login, create, update, delete, restore). Filled automatically by app.py.
"""
from models.base import db, BaseModel


class ActivityLog(BaseModel):
    __tablename__ = "activity_logs"
    __label__ = "Activity Logs"  # friendly name shown on web pages
    __group__ = "System"  # sidebar group

    # ---------- Columns ----------
    action = db.Column(db.String(20), nullable=False)
    table_name = db.Column(db.String(50), nullable=False)
    record_id = db.Column(db.Integer, nullable=True)
    details = db.Column(db.String(255), nullable=True)

    # ---------- Foreign keys ----------
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # ---------- Relationships ----------
    user = db.relationship("User", back_populates="activity_logs")  # many-to-one

    # Logs are written by the system only, so the CRUD pages show them as read-only.
    __readonly__ = True

    def __str__(self):
        return f"{self.action} on {self.table_name} #{self.record_id}"
