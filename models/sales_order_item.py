"""
SalesOrderItem model  ->  table: sales_order_items
Products inside a sales order.
"""
from models.base import db, BaseModel


class SalesOrderItem(BaseModel):
    __tablename__ = "sales_order_items"
    __label__ = "Sales Order Items"  # friendly name shown on web pages
    __group__ = "Clients & Sales"  # sidebar group

    # ---------- Columns ----------
    quantity = db.Column(db.Integer, nullable=False, info={'min': 1})
    unit_price = db.Column(db.Float, nullable=False, info={'min': 0})

    # ---------- Foreign keys ----------
    sales_order_id = db.Column(db.Integer, db.ForeignKey("sales_orders.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)

    # ---------- Relationships ----------
    sales_order = db.relationship("SalesOrder", back_populates="sales_order_items")  # many-to-one
    product = db.relationship("Product", back_populates="sales_order_items")  # many-to-one

    def __str__(self):
        return f"{self.sales_order} - {self.product} x {self.quantity}"
