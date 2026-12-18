"""
SalaryStructure model  ->  table: salary_structures
Salary breakdown for each designation.
"""
from models.base import db, BaseModel


class SalaryStructure(BaseModel):
    __tablename__ = "salary_structures"
    __label__ = "Salary Structures"  # friendly name shown on web pages
    __group__ = "Payroll"  # sidebar group

    # ---------- Columns ----------
    basic_salary = db.Column(db.Float, nullable=False, info={'min': 0})
    house_rent = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    medical_allowance = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    transport_allowance = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})

    # ---------- Foreign keys ----------
    designation_id = db.Column(db.Integer, db.ForeignKey("designations.id"), nullable=False)

    # ---------- Relationships ----------
    designation = db.relationship("Designation", back_populates="salary_structures")  # many-to-one

    def __str__(self):
        return f"{self.designation} salary structure"
