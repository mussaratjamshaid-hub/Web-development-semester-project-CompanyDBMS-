"""
User model  ->  table: users
Login accounts of people who use this system.
"""
from models.base import db, BaseModel


class User(BaseModel):
    __tablename__ = "users"
    __label__ = "Users"  # friendly name shown on web pages
    __group__ = "System"  # sidebar group

    # ---------- Columns ----------
    username = db.Column(db.String(30), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='staff', info={'choices': ['admin', 'staff']})

    # ---------- Relationships ----------
    activity_logs = db.relationship("ActivityLog", back_populates="user")  # one-to-many

    # Only an admin can add, edit or delete users from the generic CRUD pages.
    __admin_only__ = True

    def __str__(self):
        return self.username
