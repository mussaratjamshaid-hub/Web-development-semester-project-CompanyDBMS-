"""
EmployeeAddress model  ->  table: employee_addresses
Home addresses of employees.
"""
from models.base import db, BaseModel


class EmployeeAddress(BaseModel):
    __tablename__ = "employee_addresses"
    __label__ = "Employee Addresses"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    address_line = db.Column(db.String(200), nullable=False)
    city = db.Column(db.String(50), nullable=False)
    country = db.Column(db.String(50), nullable=False, default='Pakistan')
    postal_code = db.Column(db.String(10), nullable=True)

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="employee_addresses")  # many-to-one

    def __str__(self):
        return f"{self.address_line}, {self.city}"
