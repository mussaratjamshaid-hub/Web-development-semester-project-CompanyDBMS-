"""
Expense model  ->  table: expenses
Money spent by departments.
"""
from models.base import db, BaseModel


class Expense(BaseModel):
    __tablename__ = "expenses"
    __label__ = "Expenses"  # friendly name shown on web pages
    __group__ = "Finance"  # sidebar group

    # ---------- Columns ----------
    amount = db.Column(db.Float, nullable=False, info={'min': 1})
    expense_date = db.Column(db.Date, nullable=False)
    description = db.Column(db.String(255), nullable=False)

    # ---------- Foreign keys ----------
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("expense_categories.id"), nullable=False)

    # ---------- Relationships ----------
    department = db.relationship("Department", back_populates="expenses")  # many-to-one
    category = db.relationship("ExpenseCategory", back_populates="expenses")  # many-to-one

    def __str__(self):
        return f"{self.category} - Rs {self.amount:,.0f}"
