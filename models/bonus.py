"""
Bonus model  ->  table: bonuses
Extra rewards given to employees.
"""
from models.base import db, BaseModel


class Bonus(BaseModel):
    __tablename__ = "bonuses"
    __label__ = "Bonuses"  # friendly name shown on web pages
    __group__ = "Payroll"  # sidebar group

    # ---------- Columns ----------
    amount = db.Column(db.Float, nullable=False, info={'min': 1})
    reason = db.Column(db.String(200), nullable=False)
    bonus_date = db.Column(db.Date, nullable=False)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="bonuses")  # many-to-one

    def __str__(self):
        return f"{self.employee} - Rs {self.amount:,.0f}"
