"""
Department model  ->  table: departments
Departments (HR, IT, Sales ...) inside a branch.
"""
from models.base import db, BaseModel


class Department(BaseModel):
    __tablename__ = "departments"
    __label__ = "Departments"  # friendly name shown on web pages
    __group__ = "Organization"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(10), unique=True, nullable=False)
    budget = db.Column(db.Float, nullable=True, default=0.0, info={'min': 0})

    # ---------- Foreign keys ----------
    branch_id = db.Column(db.Integer, db.ForeignKey("branches.id"), nullable=False)

    # ---------- Relationships ----------
    branch = db.relationship("Branch", back_populates="departments")  # many-to-one
    employees = db.relationship("Employee", back_populates="department")  # one-to-many
    projects = db.relationship("Project", back_populates="department")  # one-to-many
    expenses = db.relationship("Expense", back_populates="department")  # one-to-many
    assets = db.relationship("Asset", back_populates="department")  # one-to-many
    job_postings = db.relationship("JobPosting", back_populates="department")  # one-to-many

    def __str__(self):
        return self.name
