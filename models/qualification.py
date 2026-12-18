"""
Qualification model  ->  table: qualifications
Education history of employees.
"""
from models.base import db, BaseModel


class Qualification(BaseModel):
    __tablename__ = "qualifications"
    __label__ = "Qualifications"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    degree = db.Column(db.String(100), nullable=False)
    institute = db.Column(db.String(150), nullable=False)
    passing_year = db.Column(db.Integer, nullable=False, info={'min': 1950, 'max': 2100})
    grade = db.Column(db.String(10), nullable=True)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="qualifications")  # many-to-one

    def __str__(self):
        return f"{self.degree} ({self.passing_year})"
