"""
AssetAssignment model  ->  table: asset_assignments
Which asset is given to which employee.
"""
from models.base import db, BaseModel


class AssetAssignment(BaseModel):
    __tablename__ = "asset_assignments"
    __label__ = "Asset Assignments"  # friendly name shown on web pages
    __group__ = "Assets & Training"  # sidebar group

    # ---------- Columns ----------
    assigned_date = db.Column(db.Date, nullable=False)
    return_date = db.Column(db.Date, nullable=True)
    remarks = db.Column(db.String(200), nullable=True)

    # ---------- Foreign keys ----------
    asset_id = db.Column(db.Integer, db.ForeignKey("assets.id"), nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    asset = db.relationship("Asset", back_populates="asset_assignments")  # many-to-one
    employee = db.relationship("Employee", back_populates="asset_assignments")  # many-to-one

    def __str__(self):
        return f"{self.asset} -> {self.employee}"
