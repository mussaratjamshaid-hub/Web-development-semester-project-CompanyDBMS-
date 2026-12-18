"""
Holiday model  ->  table: holidays
Public / company holidays.
"""
from models.base import db, BaseModel


class Holiday(BaseModel):
    __tablename__ = "holidays"
    __label__ = "Holidays"  # friendly name shown on web pages
    __group__ = "Attendance & Leave"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(100), nullable=False)
    holiday_date = db.Column(db.Date, nullable=False)
    description = db.Column(db.String(200), nullable=True)

    # ---------- Foreign keys ----------
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)

    # ---------- Relationships ----------
    company = db.relationship("Company", back_populates="holidays")  # many-to-one

    def __str__(self):
        return self.name
