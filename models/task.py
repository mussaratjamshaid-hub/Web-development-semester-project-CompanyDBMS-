"""
Task model  ->  table: tasks
Tasks inside a project.
"""
from models.base import db, BaseModel


class Task(BaseModel):
    __tablename__ = "tasks"
    __label__ = "Tasks"  # friendly name shown on web pages
    __group__ = "Projects"  # sidebar group

    # ---------- Columns ----------
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.String(10), nullable=False, default='Medium', info={'choices': ['Low', 'Medium', 'High']})
    status = db.Column(db.String(20), nullable=False, default='To Do', info={'choices': ['To Do', 'In Progress', 'Done']})

    # ---------- Foreign keys ----------
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)

    # ---------- Relationships ----------
    project = db.relationship("Project", back_populates="tasks")  # many-to-one
    time_sheets = db.relationship("TimeSheet", back_populates="task")  # one-to-many

    def __str__(self):
        return self.title
