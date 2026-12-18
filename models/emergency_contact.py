"""
EmergencyContact model  ->  table: emergency_contacts
Who to call in an emergency.
"""
from models.base import db, BaseModel


class EmergencyContact(BaseModel):
    __tablename__ = "emergency_contacts"
    __label__ = "Emergency Contacts"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    contact_name = db.Column(db.String(100), nullable=False)
    relation = db.Column(db.String(30), nullable=False)
    phone = db.Column(db.String(20), nullable=False)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="emergency_contacts")  # many-to-one

    def __str__(self):
        return self.contact_name
