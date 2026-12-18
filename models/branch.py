"""
Branch model  ->  table: branches
Office branches of a company in different cities.
"""
from models.base import db, BaseModel


class Branch(BaseModel):
    __tablename__ = "branches"
    __label__ = "Branches"  # friendly name shown on web pages
    __group__ = "Organization"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(50), nullable=False)
    address = db.Column(db.String(200), nullable=True)
    phone = db.Column(db.String(20), nullable=True)

    # ---------- Foreign keys ----------
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)

    # ---------- Relationships ----------
    company = db.relationship("Company", back_populates="branches")  # many-to-one
    departments = db.relationship("Department", back_populates="branch")  # one-to-many
    warehouses = db.relationship("Warehouse", back_populates="branch")  # one-to-many

    def __str__(self):
        return self.name
