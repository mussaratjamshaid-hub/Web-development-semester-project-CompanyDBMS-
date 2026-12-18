"""
TrainingProgram model  ->  table: training_programs
Trainings / workshops.
"""
from models.base import db, BaseModel


class TrainingProgram(BaseModel):
    __tablename__ = "training_programs"
    __label__ = "Training Programs"  # friendly name shown on web pages
    __group__ = "Assets & Training"  # sidebar group

    # ---------- Columns ----------
    title = db.Column(db.String(150), nullable=False)
    trainer = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(100), nullable=True)

    # ---------- Relationships ----------
    training_enrollments = db.relationship("TrainingEnrollment", back_populates="training_program")  # one-to-many

    def __str__(self):
        return self.title
