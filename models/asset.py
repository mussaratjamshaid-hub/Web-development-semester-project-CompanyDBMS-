"""
Asset model  ->  table: assets
Company assets (laptops, furniture, vehicles).
"""
from models.base import db, BaseModel


class Asset(BaseModel):
    __tablename__ = "assets"
    __label__ = "Assets"  # friendly name shown on web pages
    __group__ = "Assets & Training"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(120), nullable=False)
    serial_no = db.Column(db.String(50), unique=True, nullable=False)
    purchase_date = db.Column(db.Date, nullable=True)
    value = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Available', info={'choices': ['Available', 'Assigned', 'Under Repair', 'Disposed']})

    # ---------- Foreign keys ----------
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)

    # ---------- Relationships ----------
    department = db.relationship("Department", back_populates="assets")  # many-to-one
    asset_assignments = db.relationship("AssetAssignment", back_populates="asset")  # one-to-many

    def __str__(self):
        return f"{self.name} ({self.serial_no})"
