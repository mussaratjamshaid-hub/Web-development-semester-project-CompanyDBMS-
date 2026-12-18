"""
PurchaseOrderItem model  ->  table: purchase_order_items
Products inside a purchase order.
"""
from models.base import db, BaseModel


class PurchaseOrderItem(BaseModel):
    __tablename__ = "purchase_order_items"
    __label__ = "Purchase Order Items"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    quantity = db.Column(db.Integer, nullable=False, info={'min': 1})
    unit_price = db.Column(db.Float, nullable=False, info={'min': 0})

    # ---------- Foreign keys ----------
    purchase_order_id = db.Column(db.Integer, db.ForeignKey("purchase_orders.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)

    # ---------- Relationships ----------
    purchase_order = db.relationship("PurchaseOrder", back_populates="purchase_order_items")  # many-to-one
    product = db.relationship("Product", back_populates="purchase_order_items")  # many-to-one

    def __str__(self):
        return f"{self.purchase_order} - {self.product} x {self.quantity}"
