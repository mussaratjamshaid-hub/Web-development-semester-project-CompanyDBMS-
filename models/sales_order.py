"""
SalesOrder model  ->  table: sales_orders
Orders placed by clients.
"""
from models.base import db, BaseModel


class SalesOrder(BaseModel):
    __tablename__ = "sales_orders"
    __label__ = "Sales Orders"  # friendly name shown on web pages
    __group__ = "Clients & Sales"  # sidebar group

    # ---------- Columns ----------
    order_no = db.Column(db.String(20), unique=True, nullable=False)
    order_date = db.Column(db.Date, nullable=False)
    total_amount = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Pending', info={'choices': ['Pending', 'Shipped', 'Delivered', 'Cancelled']})

    # ---------- Foreign keys ----------
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=False)

    # ---------- Relationships ----------
    client = db.relationship("Client", back_populates="sales_orders")  # many-to-one
    sales_order_items = db.relationship("SalesOrderItem", back_populates="sales_order")  # one-to-many
    invoices = db.relationship("Invoice", back_populates="sales_order")  # one-to-many

    def __str__(self):
        return self.order_no
