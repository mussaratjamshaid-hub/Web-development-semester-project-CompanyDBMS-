"""
ProductCategory model  ->  table: product_categories
Groups of products.
"""
from models.base import db, BaseModel


class ProductCategory(BaseModel):
    __tablename__ = "product_categories"
    __label__ = "Product Categories"  # friendly name shown on web pages
    __group__ = "Inventory & Purchasing"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(200), nullable=True)

    # ---------- Relationships ----------
    products = db.relationship("Product", back_populates="category")  # one-to-many

    def __str__(self):
        return self.name
