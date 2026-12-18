"""
Payroll model  ->  table: payrolls
Monthly salary slips of employees.
"""
from models.base import db, BaseModel


class Payroll(BaseModel):
    __tablename__ = "payrolls"
    __label__ = "Payrolls"  # friendly name shown on web pages
    __group__ = "Payroll"  # sidebar group

    # ---------- Columns ----------
    month = db.Column(db.Integer, nullable=False, info={'min': 1, 'max': 12})
    year = db.Column(db.Integer, nullable=False, info={'min': 2000, 'max': 2100})
    basic_salary = db.Column(db.Float, nullable=False, info={'min': 0})
    allowances = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    deductions = db.Column(db.Float, nullable=False, default=0.0, info={'min': 0})
    net_salary = db.Column(db.Float, nullable=False, info={'form': False})
    payment_status = db.Column(db.String(20), nullable=False, default='Unpaid', info={'choices': ['Unpaid', 'Paid']})

    # ---------- Foreign keys ----------
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)

    # ---------- Relationships ----------
    employee = db.relationship("Employee", back_populates="payrolls")  # many-to-one

    def before_save(self):
        """Net salary is calculated automatically, the user does not type it."""
        self.net_salary = (self.basic_salary or 0) + (self.allowances or 0) - (self.deductions or 0)

    @classmethod
    def extra_validation(cls, data, record=None):
        errors = {}
        if data["deductions"] > data["basic_salary"] + data["allowances"]:
            errors["deductions"] = "Deductions cannot be more than basic salary + allowances."
        # One payroll per employee per month
        query = cls.query.filter_by(employee_id=data["employee_id"], month=data["month"],
                                    year=data["year"], is_deleted=False)
        if record is not None:
            query = query.filter(cls.id != record.id)
        if query.first():
            errors["month"] = "Payroll for this employee and month already exists."
        return errors

    def __str__(self):
        return f"{self.employee} - {self.month}/{self.year}"
