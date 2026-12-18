"""
Designation model  ->  table: designations
Job titles and their salary range.
"""
from models.base import db, BaseModel


class Designation(BaseModel):
    __tablename__ = "designations"
    __label__ = "Designations"  # friendly name shown on web pages
    __group__ = "Organization"  # sidebar group

    # ---------- Columns ----------
    title = db.Column(db.String(100), unique=True, nullable=False)
    level = db.Column(db.String(20), nullable=False, info={'choices': ['Junior', 'Mid', 'Senior', 'Manager', 'Director']})
    min_salary = db.Column(db.Float, nullable=False, info={'min': 0})
    max_salary = db.Column(db.Float, nullable=False, info={'min': 0})

    # ---------- Relationships ----------
    employees = db.relationship("Employee", back_populates="designation")  # one-to-many
    salary_structures = db.relationship("SalaryStructure", back_populates="designation")  # one-to-many
    job_postings = db.relationship("JobPosting", back_populates="designation")  # one-to-many

    def __str__(self):
        return self.title
