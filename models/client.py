"""
Client model  ->  table: clients
Customers of the company.
"""
from models.base import db, BaseModel


class Client(BaseModel):
    __tablename__ = "clients"
    __label__ = "Clients"  # friendly name shown on web pages
    __group__ = "Clients & Sales"  # sidebar group

    # ---------- Columns ----------
    company_name = db.Column(db.String(120), unique=True, nullable=False)
    contact_person = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    city = db.Column(db.String(50), nullable=True)

    # ---------- Relationships ----------
    projects = db.relationship("Project", back_populates="client")  # one-to-many
    sales_orders = db.relationship("SalesOrder", back_populates="client")  # one-to-many

    def __str__(self):
        return self.company_name
