"""
Interview model  ->  table: interviews
Interviews of candidates taken by employees.
"""
from models.base import db, BaseModel


class Interview(BaseModel):
    __tablename__ = "interviews"
    __label__ = "Interviews"  # friendly name shown on web pages
    __group__ = "Recruitment"  # sidebar group

    # ---------- Columns ----------
    interview_date = db.Column(db.Date, nullable=False)
    mode = db.Column(db.String(20), nullable=False, default='In Person', info={'choices': ['In Person', 'Online']})
    result = db.Column(db.String(20), nullable=False, default='Pending', info={'choices': ['Pending', 'Passed', 'Failed']})
    feedback = db.Column(db.Text, nullable=True)

    # ---------- Foreign keys ----------
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=False)
    interviewer_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    candidate = db.relationship("Candidate", back_populates="interviews")  # many-to-one
    interviewer = db.relationship("Employee", back_populates="interviews")  # many-to-one

    def __str__(self):
        return f"{self.candidate} - {self.interview_date}"
