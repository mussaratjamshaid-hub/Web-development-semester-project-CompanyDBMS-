"""
Company model  ->  table: companies
The main company (or group of companies).
"""
from models.base import db, BaseModel


class Company(BaseModel):
    __tablename__ = "companies"
    __label__ = "Companies"  # friendly name shown on web pages
    __group__ = "Organization"  # sidebar group

    # ---------- Columns ----------
    name = db.Column(db.String(120), unique=True, nullable=False)
    registration_no = db.Column(db.String(30), unique=True, nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    website = db.Column(db.String(120), nullable=True)
    founded_date = db.Column(db.Date, nullable=True)

    # ---------- Relationships ----------
    branches = db.relationship("Branch", back_populates="company")  # one-to-many
    announcements = db.relationship("Announcement", back_populates="company")  # one-to-many
    holidays = db.relationship("Holiday", back_populates="company")  # one-to-many

    def __str__(self):
        return self.name
