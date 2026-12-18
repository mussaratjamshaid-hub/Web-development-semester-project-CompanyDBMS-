"""
Supplier model  ->  table: suppliers
Companies we buy products from.
"""
from models.base import db, BaseModel


class Supplier(BaseModel):
    __tablename__ = "suppliers"
    __label__ = "Suppliers"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(120), unique=True, nullable=False)
    contact_person = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    city = db.Column(db.String(50), nullable=True)

    # ---------- Relationships ----------
    products = db.relationship("Product", back_populates="supplier")  # one-to-many
    purchase_orders = db.relationship("PurchaseOrder", back_populates="supplier")  # one-to-many

    def __str__(self):
        return self.name
