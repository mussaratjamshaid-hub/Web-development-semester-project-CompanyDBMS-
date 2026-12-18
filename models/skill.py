"""
Skill model  ->  table: skills
List of skills (Python, Communication ...).
"""
from models.base import db, BaseModel


class Skill(BaseModel):
    __tablename__ = "skills"
    __label__ = "Skills"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(50), unique=True, nullable=False)
    category = db.Column(db.String(30), nullable=False, info={'choices': ['Technical', 'Soft Skill', 'Management', 'Language']})

    # ---------- Relationships ----------
    employee_skills = db.relationship("EmployeeSkill", back_populates="skill")  # one-to-many

    def __str__(self):
        return self.name
