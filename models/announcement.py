"""
Announcement model  ->  table: announcements
Notices published by the company.
"""
from models.base import db, BaseModel


class Announcement(BaseModel):
    __tablename__ = "announcements"
    __label__ = "Announcements"  # friendly name shown on web pages
    __group__ = "Organization"  # sidebar group

    # ---------- Columns ----------
    title = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)
    publish_date = db.Column(db.Date, nullable=False)

    # ---------- Foreign keys ----------
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)

    # ---------- Relationships ----------
    company = db.relationship("Company", back_populates="announcements")  # many-to-one

    def __str__(self):
        return self.title
