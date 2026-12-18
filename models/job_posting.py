"""
JobPosting model  ->  table: job_postings
Open jobs the company is hiring for.
"""
from models.base import db, BaseModel


class JobPosting(BaseModel):
    __tablename__ = "job_postings"
    __label__ = "Job Postings"  # friendly name shown on web pages
    __group__ = "Recruitment"  # sidebar group

    # ---------- Columns ----------
    title = db.Column(db.String(150), nullable=False)
    vacancies = db.Column(db.Integer, nullable=False, default=1, info={'min': 1})
    closing_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Open', info={'choices': ['Open', 'Closed']})

    # ---------- Foreign keys ----------
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)
    designation_id = db.Column(db.Integer, db.ForeignKey("designations.id"), nullable=False)

    # ---------- Relationships ----------
    department = db.relationship("Department", back_populates="job_postings")  # many-to-one
    designation = db.relationship("Designation", back_populates="job_postings")  # many-to-one
    candidates = db.relationship("Candidate", back_populates="job_posting")  # one-to-many

    def __str__(self):
        return self.title
