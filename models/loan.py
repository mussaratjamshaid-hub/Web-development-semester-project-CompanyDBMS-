"""
Loan model  ->  table: loans
Loans / salary advances given to employees.
"""
from models.base import db, BaseModel


class Loan(BaseModel):
    __tablename__ = "loans"
    __label__ = "Loans"  # friendly name shown on web pages
    __group__ = "Payroll"  # sidebar group

    # ---------- Columns ----------
    amount = db.Column(db.Float, nullable=False, info={'min': 1})
    issue_date = db.Column(db.Date, nullable=False)
    installments = db.Column(db.Integer, nullable=False, info={'min': 1, 'max': 60})
    status = db.Column(db.String(20), nullable=False, default='Active', info={'choices': ['Active', 'Closed']})

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="loans")  # many-to-one

    def __str__(self):
        return f"{self.employee} - Rs {self.amount:,.0f}"
