"""
Product model  ->  table: products
Products that the company buys and sells.
"""
from models.base import db, BaseModel


class Product(BaseModel):
    __tablename__ = "products"
    __label__ = "Products"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(120), nullable=False)
    sku = db.Column(db.String(30), unique=True, nullable=False)
    unit_price = db.Column(db.Float, nullable=False, info={'min': 0})
    stock_quantity = db.Column(db.Integer, nullable=False, default=0, info={'min': 0})

    # ---------- Foreign keys ----------
    category_id = db.Column(db.Integer, db.ForeignKey("product_categories.id"), nullable=False)
    supplier_id = db.Column(db.Integer, db.ForeignKey("suppliers.id"), nullable=True)

    # ---------- Relationships ----------
    category = db.relationship("ProductCategory", back_populates="products")  # many-to-one
    supplier = db.relationship("Supplier", back_populates="products")  # many-to-one
    sales_order_items = db.relationship("SalesOrderItem", back_populates="product")  # one-to-many
    inventory_stocks = db.relationship("InventoryStock", back_populates="product")  # one-to-many
    purchase_order_items = db.relationship("PurchaseOrderItem", back_populates="product")  # one-to-many

    def __str__(self):
        return self.name
