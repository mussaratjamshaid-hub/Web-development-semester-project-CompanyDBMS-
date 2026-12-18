"""
base.py
-------
1. Creates the shared `db` object (Flask-SQLAlchemy).
2. Defines AuditMixin  -> audit + soft delete columns.
3. Defines BaseModel   -> parent class of EVERY table in this project.

Because every model inherits from BaseModel, every table automatically gets:
    id, created_by, created_at, updated_by, updated_at,
    deleted_by, deleted_at, is_deleted
"""
from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

# One db object for the whole project. app.py connects it to Flask with db.init_app(app).
db = SQLAlchemy()


class AuditMixin:
    """Reusable audit fields. A 'mixin' is a small class whose columns get copied into other classes."""

    created_by = db.Column(db.String(50), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    updated_by = db.Column(db.String(50), nullable=True)
    updated_at = db.Column(db.DateTime, nullable=True)
    deleted_by = db.Column(db.String(50), nullable=True)
    deleted_at = db.Column(db.DateTime, nullable=True)
    is_deleted = db.Column(db.Boolean, nullable=False, default=False)

    def mark_created(self, username):
        """Save who created the record and when."""
        self.created_by = username
        self.created_at = datetime.now()

    def mark_updated(self, username):
        """Save who updated the record and when."""
        self.updated_by = username
        self.updated_at = datetime.now()

    def soft_delete(self, username):
        """SOFT DELETE: we never remove the row, we only mark it as deleted."""
        self.is_deleted = True
        self.deleted_by = username
        self.deleted_at = datetime.now()

    def restore(self, username):
        """Bring a soft-deleted record back."""
        self.is_deleted = False
        self.deleted_by = None
        self.deleted_at = None
        self.mark_updated(username)

    @classmethod
    def active(cls):
        """Query of records that are NOT deleted (used for normal listing)."""
        return cls.query.filter_by(is_deleted=False)

    @classmethod
    def deleted(cls):
        """Query of soft-deleted records (used for the Recycle Bin page)."""
        return cls.query.filter_by(is_deleted=True)


class BaseModel(AuditMixin, db.Model):
    """Parent class for all tables. __abstract__ = True means: no table is created for BaseModel itself."""

    __abstract__ = True

    id = db.Column(db.Integer, primary_key=True)  # primary key of every table

    # Settings that each model can change (used by app.py and the templates)
    __label__ = "Records"  # friendly name, e.g. "Employees"
    __group__ = "Other"  # sidebar group, e.g. "Human Resources"
    __readonly__ = False       # True = only list/view pages (no add/edit/delete)
    __admin_only__ = False     # True = only an admin can add/edit this table

    def before_save(self):
        """Hook: runs just before saving. Models can override it (see Payroll)."""
        pass

    @classmethod
    def extra_validation(cls, data, record=None):
        """Hook: extra business rules. Return a dict like {"field": "error message"}."""
        return {}
