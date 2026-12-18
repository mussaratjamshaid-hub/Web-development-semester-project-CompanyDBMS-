"""
Project model  ->  table: projects
Projects run by departments (optionally for a client).
"""
from models.base import db, BaseModel


class Project(BaseModel):
    __tablename__ = "projects"
    __label__ = "Projects"  # friendly name shown on web pages
    __group__ = "Projects"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(150), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)
    budget = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Planned', info={'choices': ['Planned', 'In Progress', 'Completed', 'On Hold']})

    # ---------- Foreign keys ----------
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=True)

    # ---------- Relationships ----------
    department = db.relationship("Department", back_populates="projects")  # many-to-one
    client = db.relationship("Client", back_populates="projects")  # many-to-one
    project_assignments = db.relationship("ProjectAssignment", back_populates="project")  # one-to-many
    tasks = db.relationship("Task", back_populates="project")  # one-to-many

    def __str__(self):
        return self.name
