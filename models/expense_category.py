"""
ExpenseCategory model  ->  table: expense_categories
Types of expenses (Rent, Travel ...).
"""
from models.base import db, BaseModel


class ExpenseCategory(BaseModel):
    __tablename__ = "expense_categories"
    __label__ = "Expense Categories"  # friendly name shown on web pages
    __group__ = "Finance"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(200), nullable=True)

    # ---------- Relationships ----------
    expenses = db.relationship("Expense", back_populates="category")  # one-to-many

    def __str__(self):
        return self.name
