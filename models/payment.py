"""
Payment model  ->  table: payments
Payments received against invoices.
"""
from models.base import db, BaseModel


class Payment(BaseModel):
    __tablename__ = "payments"
    __label__ = "Payments"  # friendly name shown on web pages
    __group__ = "Finance"  # sidebar group

    # ---------- Columns ----------
    payment_date = db.Column(db.Date, nullable=False)
    amount = db.Column(db.Float, nullable=False, info={'min': 1})
    method = db.Column(db.String(20), nullable=False, info={'choices': ['Cash', 'Bank Transfer', 'Cheque', 'Card']})

    # ---------- Foreign keys ----------
    invoice_id = db.Column(db.Integer, db.ForeignKey("invoices.id"), nullable=False)

    # ---------- Relationships ----------
    invoice = db.relationship("Invoice", back_populates="payments")  # many-to-one

    def __str__(self):
        return f"{self.invoice} - Rs {self.amount:,.0f}"
