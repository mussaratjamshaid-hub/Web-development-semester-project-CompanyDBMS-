"""
Candidate model  ->  table: candidates
People who applied for a job.
"""
from models.base import db, BaseModel


class Candidate(BaseModel):
    __tablename__ = "candidates"
    __label__ = "Candidates"  # friendly name shown on web pages
    __group__ = "Recruitment"  # sidebar group

    # ---------- Columns ----------
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    status = db.Column(db.String(20), nullable=False, default='Applied', info={'choices': ['Applied', 'Shortlisted', 'Hired', 'Rejected']})

    # ---------- Foreign keys ----------
    job_posting_id = db.Column(db.Integer, db.ForeignKey("job_postings.id"), nullable=False)

    # ---------- Relationships ----------
    job_posting = db.relationship("JobPosting", back_populates="candidates")  # many-to-one
    interviews = db.relationship("Interview", back_populates="candidate")  # one-to-many

    def __str__(self):
        return self.full_name
