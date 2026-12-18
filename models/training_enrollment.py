"""
TrainingEnrollment model  ->  table: training_enrollments
Link table (many-to-many) between training programs and employees.
"""
from models.base import db, BaseModel


class TrainingEnrollment(BaseModel):
    __tablename__ = "training_enrollments"
    __label__ = "Training Enrollments"  # friendly name shown on web pages
    __group__ = "Assets & Training"  # sidebar group

    # ---------- Columns ----------
    status = db.Column(db.String(20), nullable=False, default='Enrolled', info={'choices': ['Enrolled', 'Completed', 'Dropped']})
    score = db.Column(db.Integer, nullable=True, info={'min': 0, 'max': 100})

    # ---------- Foreign keys ----------
    training_program_id = db.Column(db.Integer, db.ForeignKey("training_programs.id"), nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    training_program = db.relationship("TrainingProgram", back_populates="training_enrollments")  # many-to-one
    employee = db.relationship("Employee", back_populates="training_enrollments")  # many-to-one

    def __str__(self):
        return f"{self.employee} in {self.training_program}"
