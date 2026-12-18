"""
InventoryStock model  ->  table: inventory_stocks
How many units of a product are in a warehouse.
"""
from models.base import db, BaseModel


class InventoryStock(BaseModel):
    __tablename__ = "inventory_stocks"
    __label__ = "Inventory Stock"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    quantity = db.Column(db.Integer, nullable=False, default=0, info={'min': 0})
    last_checked = db.Column(db.Date, nullable=True)

    # ---------- Foreign keys ----------
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    warehouse_id = db.Column(db.Integer, db.ForeignKey("warehouses.id"), nullable=False)

    # ---------- Relationships ----------
    product = db.relationship("Product", back_populates="inventory_stocks")  # many-to-one
    warehouse = db.relationship("Warehouse", back_populates="inventory_stocks")  # many-to-one

    def __str__(self):
        return f"{self.product} @ {self.warehouse}"
