"""
Employee model  ->  table: employees
Main record of every employee.
"""
from models.base import db, BaseModel


class Employee(BaseModel):
    __tablename__ = "employees"
    __label__ = "Employees"  # friendly name shown on web pages
    __group__ = "Human Resources"  # sidebar group

    # ---------- Columns ----------
    employee_code = db.Column(db.String(20), unique=True, nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    gender = db.Column(db.String(10), nullable=True, info={'choices': ['Male', 'Female', 'Other']})
    date_of_birth = db.Column(db.Date, nullable=True)
    hire_date = db.Column(db.Date, nullable=False)
    salary = db.Column(db.Float, nullable=False, info={'min': 0})
    status = db.Column(db.String(20), nullable=False, default='Active', info={'choices': ['Active', 'On Leave', 'Resigned']})

    # ---------- Foreign keys ----------
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)
    designation_id = db.Column(db.Integer, db.ForeignKey("designations.id"), nullable=False)

    # ---------- Relationships ----------
    department = db.relationship("Department", back_populates="employees")  # many-to-one
    designation = db.relationship("Designation", back_populates="employees")  # many-to-one
    employee_addresses = db.relationship("EmployeeAddress", back_populates="employee")  # one-to-many
    emergency_contacts = db.relationship("EmergencyContact", back_populates="employee")  # one-to-many
    qualifications = db.relationship("Qualification", back_populates="employee")  # one-to-many
    employee_skills = db.relationship("EmployeeSkill", back_populates="employee")  # one-to-many
    performance_reviews = db.relationship("PerformanceReview", back_populates="employee")  # one-to-many
    attendances = db.relationship("Attendance", back_populates="employee")  # one-to-many
    leave_requests = db.relationship("LeaveRequest", back_populates="employee")  # one-to-many
    employee_shifts = db.relationship("EmployeeShift", back_populates="employee")  # one-to-many
    payrolls = db.relationship("Payroll", back_populates="employee")  # one-to-many
    bonuses = db.relationship("Bonus", back_populates="employee")  # one-to-many
    loans = db.relationship("Loan", back_populates="employee")  # one-to-many
    project_assignments = db.relationship("ProjectAssignment", back_populates="employee")  # one-to-many
    time_sheets = db.relationship("TimeSheet", back_populates="employee")  # one-to-many
    asset_assignments = db.relationship("AssetAssignment", back_populates="employee")  # one-to-many
    training_enrollments = db.relationship("TrainingEnrollment", back_populates="employee")  # one-to-many
    interviews = db.relationship("Interview", back_populates="interviewer")  # one-to-many

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
