"""
models package
--------------
Importing every model here 'registers' it with SQLAlchemy.
app.py imports this package BEFORE calling db.create_all(), so all tables get created.
"""
from models.base import db, BaseModel

# System
from models.user import User
from models.activity_log import ActivityLog

# Organization
from models.company import Company
from models.branch import Branch
from models.department import Department
from models.designation import Designation
from models.announcement import Announcement

# Human Resources
from models.employee import Employee
from models.employee_address import EmployeeAddress
from models.emergency_contact import EmergencyContact
from models.qualification import Qualification
from models.skill import Skill
from models.employee_skill import EmployeeSkill
from models.performance_review import PerformanceReview

# Attendance & Leave
from models.attendance import Attendance
from models.leave_type import LeaveType
from models.leave_request import LeaveRequest
from models.holiday import Holiday
from models.shift import Shift
from models.employee_shift import EmployeeShift

# Payroll
from models.salary_structure import SalaryStructure
from models.payroll import Payroll
from models.bonus import Bonus
from models.loan import Loan

# Clients & Sales
from models.client import Client
from models.sales_order import SalesOrder
from models.sales_order_item import SalesOrderItem

# Projects
from models.project import Project
from models.project_assignment import ProjectAssignment
from models.task import Task
from models.time_sheet import TimeSheet

# Inventory & Purchasing
from models.supplier import Supplier
from models.product_category import ProductCategory
from models.product import Product
from models.warehouse import Warehouse
from models.inventory_stock import InventoryStock
from models.purchase_order import PurchaseOrder
from models.purchase_order_item import PurchaseOrderItem

# Finance
from models.expense_category import ExpenseCategory
from models.expense import Expense
from models.invoice import Invoice
from models.payment import Payment

# Assets & Training
from models.asset import Asset
from models.asset_assignment import AssetAssignment
from models.training_program import TrainingProgram
from models.training_enrollment import TrainingEnrollment

# Recruitment
from models.job_posting import JobPosting
from models.candidate import Candidate
from models.interview import Interview

# List of all models in the order they appear in the sidebar.
ALL_MODELS = [
    Company,
    Branch,
    Department,
    Designation,
    Announcement,
    Employee,
    EmployeeAddress,
    EmergencyContact,
    Qualification,
    Skill,
    EmployeeSkill,
    PerformanceReview,
    Attendance,
    LeaveType,
    LeaveRequest,
    Holiday,
    Shift,
    EmployeeShift,
    SalaryStructure,
    Payroll,
    Bonus,
    Loan,
    Client,
    SalesOrder,
    SalesOrderItem,
    Project,
    ProjectAssignment,
    Task,
    TimeSheet,
    Supplier,
    ProductCategory,
    Product,
    Warehouse,
    InventoryStock,
    PurchaseOrder,
    PurchaseOrderItem,
    ExpenseCategory,
    Expense,
    Invoice,
    Payment,
    Asset,
    AssetAssignment,
    TrainingProgram,
    TrainingEnrollment,
    JobPosting,
    Candidate,
    Interview,
    User,
    ActivityLog,
]
