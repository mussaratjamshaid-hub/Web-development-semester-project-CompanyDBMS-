"""
PerformanceReview model  ->  table: performance_reviews
Yearly or quarterly reviews.
"""
from models.base import db, BaseModel


class PerformanceReview(BaseModel):
    __tablename__ = "performance_reviews"
    __label__ = "Performance Reviews"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    review_date = db.Column(db.Date, nullable=False)
    rating = db.Column(db.Integer, nullable=False, info={'min': 1, 'max': 5})
    comments = db.Column(db.Text, nullable=True)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="performance_reviews")  # many-to-one

    def __str__(self):
        return f"{self.employee} - {self.rating}/5"
