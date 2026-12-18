"""
Warehouse model  ->  table: warehouses
Stores where stock is kept.
"""
from models.base import db, BaseModel


class Warehouse(BaseModel):
    __tablename__ = "warehouses"
    __label__ = "Warehouses"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(150), nullable=True)
    capacity = db.Column(db.Integer, nullable=True, info={'min': 0})

    # ---------- Foreign keys ----------
    branch_id = db.Column(db.Integer, db.ForeignKey("branches.id"), nullable=False)

    # ---------- Relationships ----------
    branch = db.relationship("Branch", back_populates="warehouses")  # many-to-one
    inventory_stocks = db.relationship("InventoryStock", back_populates="warehouse")  # one-to-many

    def __str__(self):
        return self.name
