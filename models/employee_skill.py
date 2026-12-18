"""
EmployeeSkill model  ->  table: employee_skills
Link table (many-to-many) between employees and skills.
"""
from models.base import db, BaseModel


class EmployeeSkill(BaseModel):
    __tablename__ = "employee_skills"
    __label__ = "Employee Skills"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    proficiency = db.Column(db.String(20), nullable=False, info={'choices': ['Beginner', 'Intermediate', 'Expert']})

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey("skills.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="employee_skills")  # many-to-one
    skill = db.relationship("Skill", back_populates="employee_skills")  # many-to-one

    def __str__(self):
        return f"{self.employee} - {self.skill}"
