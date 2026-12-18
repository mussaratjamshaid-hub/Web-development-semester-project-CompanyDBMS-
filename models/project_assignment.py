"""
ProjectAssignment model  ->  table: project_assignments
Link table (many-to-many) between projects and employees.
"""
from models.base import db, BaseModel


class ProjectAssignment(BaseModel):
    __tablename__ = "project_assignments"
    __label__ = "Project Assignments"  # friendly name shown on web pages
    __group__ = "Projects"  # sidebar group

    # ---------- Columns ----------
    role = db.Column(db.String(50), nullable=False)
    assigned_date = db.Column(db.Date, nullable=False)

    # ---------- Foreign keys ----------
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    project = db.relationship("Project", back_populates="project_assignments")  # many-to-one
    employee = db.relationship("Employee", back_populates="project_assignments")  # many-to-one

    def __str__(self):
        return f"{self.employee} on {self.project}"
