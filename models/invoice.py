"""
Invoice model  ->  table: invoices
Bills sent to clients for sales orders.
"""
from models.base import db, BaseModel


class Invoice(BaseModel):
    __tablename__ = "invoices"
    __label__ = "Invoices"  # friendly name shown on web pages
    __group__ = "Finance"  # sidebar group

    # ---------- Columns ----------
    invoice_no = db.Column(db.String(20), unique=True, nullable=False)
    invoice_date = db.Column(db.Date, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    amount = db.Column(db.Float, nullable=False, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Unpaid', info={'choices': ['Unpaid', 'Paid', 'Overdue']})

    # ---------- Foreign keys ----------
    sales_order_id = db.Column(db.Integer, db.ForeignKey("sales_orders.id"), nullable=False)

    # ---------- Relationships ----------
    sales_order = db.relationship("SalesOrder", back_populates="invoices")  # many-to-one
    payments = db.relationship("Payment", back_populates="invoice")  # one-to-many

    def __str__(self):
        return self.invoice_no
