"""
PurchaseOrder model  ->  table: purchase_orders
Orders we place with suppliers.
"""
from models.base import db, BaseModel


class PurchaseOrder(BaseModel):
    __tablename__ = "purchase_orders"
    __label__ = "Purchase Orders"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    po_number = db.Column(db.String(20), unique=True, nullable=False)
    order_date = db.Column(db.Date, nullable=False)
    total_amount = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Pending', info={'choices': ['Pending', 'Received', 'Cancelled']})

    # ---------- Foreign keys ----------
    supplier_id = db.Column(db.Integer, db.ForeignKey("suppliers.id"), nullable=False)

    # ---------- Relationships ----------
    supplier = db.relationship("Supplier", back_populates="purchase_orders")  # many-to-one
    purchase_order_items = db.relationship("PurchaseOrderItem", back_populates="purchase_order")  # one-to-many

    def __str__(self):
        return self.po_number
