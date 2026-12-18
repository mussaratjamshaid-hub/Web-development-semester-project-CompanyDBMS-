"""
seed_data.py
------------
Adds sample (demo) data the first time the project runs.
If the 'users' table already has data, nothing is added again.

Login accounts created here:
    admin / admin123   (role: admin  -> can delete and restore)
    staff / staff123   (role: staff  -> can add, view and edit)
"""
from datetime import date, time, timedelta

from werkzeug.security import generate_password_hash

from models import (
    db, User, Company, Branch, Department, Designation, Announcement,
    Employee, EmployeeAddress, EmergencyContact, Qualification, Skill, EmployeeSkill,
    PerformanceReview, Attendance, LeaveType, LeaveRequest, Holiday, Shift, EmployeeShift,
    SalaryStructure, Payroll, Bonus, Loan, Client, Project, ProjectAssignment, Task, TimeSheet,
    SalesOrder, SalesOrderItem, Supplier, ProductCategory, Product, Warehouse, InventoryStock,
    PurchaseOrder, PurchaseOrderItem, ExpenseCategory, Expense, Invoice, Payment, Asset,
    AssetAssignment, TrainingProgram, TrainingEnrollment, JobPosting, Candidate, Interview,
)


def add(record):
    """Small helper: fill the audit field 'created_by' and add the record to the session."""
    record.created_by = "system"
    record.before_save()
    db.session.add(record)
    return record


def seed_database():
    if User.query.first():
        return  # data already exists

    # ---------------- Users ----------------
    add(User(username="admin", email="admin@techvision.pk", full_name="System Administrator",
             password_hash=generate_password_hash("admin123", method="pbkdf2:sha256"), role="admin"))
    add(User(username="staff", email="staff@techvision.pk", full_name="Office Staff",
             password_hash=generate_password_hash("staff123", method="pbkdf2:sha256"), role="staff"))

    # ---------------- Organization ----------------
    company = add(Company(name="TechVision Solutions Pvt Ltd", registration_no="SECP-0098231",
                          email="info@techvision.pk", phone="+92-42-35761234",
                          website="www.techvision.pk", founded_date=date(2012, 3, 15)))
    lahore = add(Branch(company=company, name="Head Office Lahore", city="Lahore",
                        address="31-A Gulberg III, Lahore", phone="+92-42-35761234"))
    karachi = add(Branch(company=company, name="Karachi Branch", city="Karachi",
                         address="Plot 12, Shahrah-e-Faisal, Karachi", phone="+92-21-34561234"))
    islamabad = add(Branch(company=company, name="Islamabad Branch", city="Islamabad",
                           address="Blue Area, Islamabad", phone="+92-51-2876543"))

    hr = add(Department(branch=lahore, name="Human Resources", code="HR", budget=1500000))
    it = add(Department(branch=lahore, name="Information Technology", code="IT", budget=5000000))
    sales = add(Department(branch=karachi, name="Sales & Marketing", code="SAL", budget=3000000))
    finance = add(Department(branch=islamabad, name="Finance & Accounts", code="FIN", budget=2000000))

    junior = add(Designation(title="Junior Developer", level="Junior", min_salary=60000, max_salary=100000))
    senior = add(Designation(title="Senior Developer", level="Senior", min_salary=150000, max_salary=300000))
    hr_officer = add(Designation(title="HR Officer", level="Mid", min_salary=70000, max_salary=120000))
    sales_exec = add(Designation(title="Sales Executive", level="Mid", min_salary=65000, max_salary=130000))
    manager = add(Designation(title="Department Manager", level="Manager", min_salary=200000, max_salary=400000))

    add(Announcement(company=company, title="Annual Dinner 2026",
                     message="The annual company dinner will be held on 20 December at Pearl Continental.",
                     publish_date=date(2026, 11, 1)))
    add(Announcement(company=company, title="New Leave Policy",
                     message="Employees can now apply for leave online through the HR portal.",
                     publish_date=date(2026, 10, 5)))
    add(Announcement(company=company, title="Office Timing Change",
                     message="From next month office timing will be 9:00 AM to 5:30 PM.",
                     publish_date=date(2026, 9, 20)))

    # ---------------- Employees ----------------
    ali = add(Employee(department=it, designation=senior, employee_code="EMP-001", first_name="Ali",
                       last_name="Raza", email="ali.raza@techvision.pk", phone="0300-1234567", gender="Male",
                       date_of_birth=date(1992, 5, 10), hire_date=date(2018, 1, 15), salary=220000))
    sara = add(Employee(department=hr, designation=hr_officer, employee_code="EMP-002", first_name="Sara",
                        last_name="Khan", email="sara.khan@techvision.pk", phone="0321-7654321", gender="Female",
                        date_of_birth=date(1995, 8, 22), hire_date=date(2020, 6, 1), salary=95000))
    usman = add(Employee(department=it, designation=junior, employee_code="EMP-003", first_name="Usman",
                         last_name="Tariq", email="usman.tariq@techvision.pk", phone="0333-1112233", gender="Male",
                         date_of_birth=date(2000, 2, 14), hire_date=date(2024, 3, 1), salary=75000))
    ayesha = add(Employee(department=sales, designation=sales_exec, employee_code="EMP-004", first_name="Ayesha",
                          last_name="Malik", email="ayesha.malik@techvision.pk", phone="0345-9988776",
                          gender="Female", date_of_birth=date(1997, 11, 3), hire_date=date(2022, 9, 12),
                          salary=110000))
    bilal = add(Employee(department=finance, designation=manager, employee_code="EMP-005", first_name="Bilal",
                         last_name="Ahmed", email="bilal.ahmed@techvision.pk", phone="0312-4455667", gender="Male",
                         date_of_birth=date(1985, 7, 30), hire_date=date(2015, 4, 20), salary=320000))
    employees = [ali, sara, usman, ayesha, bilal]

    add(EmployeeAddress(employee=ali, address_line="House 22, Street 5, Johar Town", city="Lahore", postal_code="54782"))
    add(EmployeeAddress(employee=sara, address_line="Flat 4B, Model Town", city="Lahore", postal_code="54700"))
    add(EmployeeAddress(employee=usman, address_line="House 9, DHA Phase 5", city="Lahore", postal_code="54792"))
    add(EmployeeAddress(employee=ayesha, address_line="Block 13-D, Gulshan-e-Iqbal", city="Karachi", postal_code="75300"))
    add(EmployeeAddress(employee=bilal, address_line="Street 40, F-8/2", city="Islamabad", postal_code="44000"))

    add(EmergencyContact(employee=ali, contact_name="Hamza Raza", relation="Brother", phone="0300-7778889"))
    add(EmergencyContact(employee=sara, contact_name="Nadia Khan", relation="Mother", phone="0321-1231231"))
    add(EmergencyContact(employee=usman, contact_name="Tariq Mehmood", relation="Father", phone="0333-4564564"))
    add(EmergencyContact(employee=ayesha, contact_name="Imran Malik", relation="Husband", phone="0345-1112223"))

    add(Qualification(employee=ali, degree="BS Computer Science", institute="FAST NUCES", passing_year=2014, grade="3.5 CGPA"))
    add(Qualification(employee=sara, degree="MBA HRM", institute="University of the Punjab", passing_year=2019, grade="A"))
    add(Qualification(employee=usman, degree="BS Data Science", institute="The Superior University", passing_year=2023, grade="3.6 CGPA"))
    add(Qualification(employee=bilal, degree="ACCA", institute="ACCA Pakistan", passing_year=2010, grade="Pass"))

    python = add(Skill(name="Python", category="Technical"))
    flask = add(Skill(name="Flask", category="Technical"))
    communication = add(Skill(name="Communication", category="Soft Skill"))
    leadership = add(Skill(name="Leadership", category="Management"))
    add(Skill(name="English", category="Language"))

    add(EmployeeSkill(employee=ali, skill=python, proficiency="Expert"))
    add(EmployeeSkill(employee=ali, skill=flask, proficiency="Expert"))
    add(EmployeeSkill(employee=usman, skill=python, proficiency="Intermediate"))
    add(EmployeeSkill(employee=sara, skill=communication, proficiency="Expert"))
    add(EmployeeSkill(employee=bilal, skill=leadership, proficiency="Expert"))

    add(PerformanceReview(employee=ali, review_date=date(2026, 6, 30), rating=5, comments="Excellent technical lead."))
    add(PerformanceReview(employee=usman, review_date=date(2026, 6, 30), rating=4, comments="Fast learner."))
    add(PerformanceReview(employee=ayesha, review_date=date(2026, 6, 30), rating=4, comments="Met sales targets."))

    # ---------------- Attendance & Leave ----------------
    for emp in employees:
        add(Attendance(employee=emp, attendance_date=date(2026, 11, 9), check_in=time(9, 0),
                       check_out=time(17, 30), status="Present"))
    add(Attendance(employee=usman, attendance_date=date(2026, 11, 10), check_in=time(9, 40),
                   check_out=time(17, 30), status="Late"))

    annual = add(LeaveType(name="Annual Leave", max_days=20, description="Paid yearly leave"))
    sick = add(LeaveType(name="Sick Leave", max_days=10, description="Leave for illness"))
    add(LeaveType(name="Casual Leave", max_days=5, description="Short personal leave"))

    add(LeaveRequest(employee=sara, leave_type=annual, start_date=date(2026, 12, 22), end_date=date(2026, 12, 26),
                     reason="Family wedding", status="Approved"))
    add(LeaveRequest(employee=usman, leave_type=sick, start_date=date(2026, 11, 3), end_date=date(2026, 11, 4),
                     reason="Fever", status="Approved"))
    add(LeaveRequest(employee=ayesha, leave_type=annual, start_date=date(2026, 12, 1), end_date=date(2026, 12, 3),
                     reason="Travelling to hometown", status="Pending"))

    add(Holiday(company=company, name="Quaid-e-Azam Day", holiday_date=date(2026, 12, 25), description="Public holiday"))
    add(Holiday(company=company, name="Pakistan Day", holiday_date=date(2027, 3, 23), description="Public holiday"))
    add(Holiday(company=company, name="Labour Day", holiday_date=date(2027, 5, 1), description="Public holiday"))

    morning = add(Shift(name="Morning", start_time=time(9, 0), end_time=time(17, 0)))
    evening = add(Shift(name="Evening", start_time=time(14, 0), end_time=time(22, 0)))
    add(Shift(name="Night", start_time=time(22, 0), end_time=time(6, 0)))

    add(EmployeeShift(employee=ali, shift=morning, start_date=date(2026, 1, 1)))
    add(EmployeeShift(employee=usman, shift=evening, start_date=date(2026, 7, 1)))
    add(EmployeeShift(employee=sara, shift=morning, start_date=date(2026, 1, 1)))

    # ---------------- Payroll ----------------
    add(SalaryStructure(designation=junior, basic_salary=60000, house_rent=8000, medical_allowance=4000, transport_allowance=3000))
    add(SalaryStructure(designation=senior, basic_salary=170000, house_rent=30000, medical_allowance=12000, transport_allowance=8000))
    add(SalaryStructure(designation=hr_officer, basic_salary=75000, house_rent=12000, medical_allowance=5000, transport_allowance=3000))

    for emp in employees:
        add(Payroll(employee=emp, month=10, year=2026, basic_salary=emp.salary, allowances=10000,
                    deductions=round(emp.salary * 0.05), payment_status="Paid"))

    add(Bonus(employee=ali, amount=50000, reason="Project delivered before deadline", bonus_date=date(2026, 8, 31)))
    add(Bonus(employee=ayesha, amount=30000, reason="Best sales of the quarter", bonus_date=date(2026, 9, 30)))
    add(Bonus(employee=usman, amount=15000, reason="Employee of the month", bonus_date=date(2026, 10, 31)))

    add(Loan(employee=usman, amount=100000, issue_date=date(2026, 5, 1), installments=10, status="Active"))
    add(Loan(employee=sara, amount=50000, issue_date=date(2025, 1, 10), installments=5, status="Closed"))

    # ---------------- Clients & Projects ----------------
    crescent = add(Client(company_name="Crescent Textiles", contact_person="Faisal Qureshi",
                     email="faisal@crescenttex.pk", phone="0300-5556667", city="Faisalabad"))
    green_valley = add(Client(company_name="Green Valley Foods", contact_person="Hina Shah",
                      email="hina@greenvalley.pk", phone="0321-9090909", city="Lahore"))
    add(Client(company_name="Metro Logistics", contact_person="Kamran Ali",
               email="kamran@metrologistics.pk", phone="0333-8080808", city="Karachi"))

    erp = add(Project(department=it, client=crescent, name="ERP System for Crescent", start_date=date(2026, 2, 1),
                      end_date=date(2026, 12, 31), budget=4500000, status="In Progress"))
    web = add(Project(department=it, client=green_valley, name="E-Commerce Website", start_date=date(2026, 6, 1),
                      end_date=date(2027, 1, 31), budget=1800000, status="In Progress"))
    hr_portal = add(Project(department=hr, name="Internal HR Portal", start_date=date(2026, 9, 1),
                            budget=500000, status="Planned"))

    add(ProjectAssignment(project=erp, employee=ali, role="Team Lead", assigned_date=date(2026, 2, 1)))
    add(ProjectAssignment(project=erp, employee=usman, role="Backend Developer", assigned_date=date(2026, 3, 1)))
    add(ProjectAssignment(project=web, employee=usman, role="Flask Developer", assigned_date=date(2026, 6, 1)))
    add(ProjectAssignment(project=hr_portal, employee=sara, role="Business Analyst", assigned_date=date(2026, 9, 1)))

    task1 = add(Task(project=erp, title="Design database schema", description="Create ERD and tables.",
                     due_date=date(2026, 3, 15), priority="High", status="Done"))
    task2 = add(Task(project=erp, title="Build payroll module", description="CRUD for payroll.",
                     due_date=date(2026, 11, 30), priority="High", status="In Progress"))
    task3 = add(Task(project=web, title="Product listing page", description="Show products with filters.",
                     due_date=date(2026, 12, 15), priority="Medium", status="To Do"))

    add(TimeSheet(employee=ali, task=task1, work_date=date(2026, 3, 10), hours=8, notes="ERD finalized"))
    add(TimeSheet(employee=usman, task=task2, work_date=date(2026, 11, 9), hours=7.5, notes="Payroll models"))
    add(TimeSheet(employee=usman, task=task3, work_date=date(2026, 11, 10), hours=4, notes="Template work"))

    # ---------------- Inventory & Purchasing ----------------
    dell = add(Supplier(name="Dell Pakistan", contact_person="Adeel Butt", email="sales@dellpk.com",
                        phone="042-111222333", city="Lahore"))
    office_mart = add(Supplier(name="Office Mart", contact_person="Rashid Iqbal", email="orders@officemart.pk",
                               phone="021-34567890", city="Karachi"))
    add(Supplier(name="Paper World", contact_person="Saad Javed", email="info@paperworld.pk",
                 phone="051-2223344", city="Islamabad"))

    electronics = add(ProductCategory(name="Electronics", description="Laptops, monitors, accessories"))
    stationery = add(ProductCategory(name="Stationery", description="Paper, pens, files"))
    add(ProductCategory(name="Software Licenses", description="Yearly software subscriptions"))

    laptop = add(Product(category=electronics, supplier=dell, name="Dell Latitude 5440", sku="DL-5440",
                         unit_price=245000, stock_quantity=12))
    monitor = add(Product(category=electronics, supplier=dell, name="Dell 24 inch Monitor", sku="DL-MON24",
                          unit_price=48000, stock_quantity=20))
    paper = add(Product(category=stationery, supplier=office_mart, name="A4 Paper Rim", sku="ST-A4",
                        unit_price=1800, stock_quantity=200))

    main_store = add(Warehouse(branch=lahore, name="Lahore Main Store", location="Basement, Head Office", capacity=1000))
    khi_store = add(Warehouse(branch=karachi, name="Karachi Store", location="Ground Floor", capacity=500))

    add(InventoryStock(product=laptop, warehouse=main_store, quantity=8, last_checked=date(2026, 11, 1)))
    add(InventoryStock(product=laptop, warehouse=khi_store, quantity=4, last_checked=date(2026, 11, 1)))
    add(InventoryStock(product=monitor, warehouse=main_store, quantity=20, last_checked=date(2026, 11, 1)))
    add(InventoryStock(product=paper, warehouse=khi_store, quantity=200, last_checked=date(2026, 11, 1)))

    po1 = add(PurchaseOrder(supplier=dell, po_number="PO-2026-001", order_date=date(2026, 10, 1),
                            total_amount=2410000, status="Received"))
    po2 = add(PurchaseOrder(supplier=office_mart, po_number="PO-2026-002", order_date=date(2026, 11, 5),
                            total_amount=90000, status="Pending"))
    add(PurchaseOrderItem(purchase_order=po1, product=laptop, quantity=8, unit_price=245000))
    add(PurchaseOrderItem(purchase_order=po1, product=monitor, quantity=9, unit_price=50000))
    add(PurchaseOrderItem(purchase_order=po2, product=paper, quantity=50, unit_price=1800))

    # ---------------- Sales & Finance ----------------
    so1 = add(SalesOrder(client=crescent, order_no="SO-2026-001", order_date=date(2026, 9, 15),
                         total_amount=490000, status="Delivered"))
    so2 = add(SalesOrder(client=green_valley, order_no="SO-2026-002", order_date=date(2026, 10, 20),
                         total_amount=96000, status="Shipped"))
    add(SalesOrderItem(sales_order=so1, product=laptop, quantity=2, unit_price=245000))
    add(SalesOrderItem(sales_order=so2, product=monitor, quantity=2, unit_price=48000))

    inv1 = add(Invoice(sales_order=so1, invoice_no="INV-1001", invoice_date=date(2026, 9, 16),
                       due_date=date(2026, 10, 16), amount=490000, status="Paid"))
    inv2 = add(Invoice(sales_order=so2, invoice_no="INV-1002", invoice_date=date(2026, 10, 21),
                       due_date=date(2026, 11, 20), amount=96000, status="Unpaid"))
    add(Payment(invoice=inv1, payment_date=date(2026, 10, 10), amount=490000, method="Bank Transfer"))
    add(Payment(invoice=inv2, payment_date=date(2026, 11, 5), amount=40000, method="Cheque"))

    rent = add(ExpenseCategory(name="Office Rent", description="Monthly building rent"))
    travel = add(ExpenseCategory(name="Travel", description="Business trips"))
    utilities = add(ExpenseCategory(name="Utilities", description="Electricity, gas, internet"))
    add(Expense(department=hr, category=rent, amount=350000, expense_date=date(2026, 11, 1), description="November rent"))
    add(Expense(department=sales, category=travel, amount=45000, expense_date=date(2026, 10, 18), description="Client visit to Faisalabad"))
    add(Expense(department=it, category=utilities, amount=28000, expense_date=date(2026, 11, 2), description="Fiber internet bill"))

    # ---------------- Assets & Training ----------------
    a1 = add(Asset(department=it, name="Dell Latitude Laptop", serial_no="SN-LAP-001",
                   purchase_date=date(2026, 10, 2), value=245000, status="Assigned"))
    a2 = add(Asset(department=it, name="Dell Latitude Laptop", serial_no="SN-LAP-002",
                   purchase_date=date(2026, 10, 2), value=245000, status="Assigned"))
    add(Asset(department=hr, name="Office Printer", serial_no="SN-PRN-001",
              purchase_date=date(2025, 5, 12), value=85000, status="Available"))
    add(AssetAssignment(asset=a1, employee=ali, assigned_date=date(2026, 10, 3), remarks="With charger and bag"))
    add(AssetAssignment(asset=a2, employee=usman, assigned_date=date(2026, 10, 3), remarks="New laptop"))

    flask_training = add(TrainingProgram(title="Flask Web Development", trainer="Ali Raza",
                                         start_date=date(2026, 11, 16), end_date=date(2026, 11, 20), location="Lahore Lab 2"))
    lead_training = add(TrainingProgram(title="Leadership Skills", trainer="Dr. Asim Javed",
                                        start_date=date(2026, 12, 7), end_date=date(2026, 12, 8), location="Online"))
    add(TrainingEnrollment(training_program=flask_training, employee=usman, status="Enrolled"))
    add(TrainingEnrollment(training_program=lead_training, employee=sara, status="Enrolled"))
    add(TrainingEnrollment(training_program=lead_training, employee=ayesha, status="Completed", score=88))

    # ---------------- Recruitment ----------------
    job1 = add(JobPosting(department=it, designation=junior, title="Junior Python Developer", vacancies=2,
                          closing_date=date(2026, 12, 15), status="Open"))
    job2 = add(JobPosting(department=sales, designation=sales_exec, title="Sales Executive", vacancies=1,
                          closing_date=date(2026, 11, 30), status="Open"))
    c1 = add(Candidate(job_posting=job1, full_name="Hamza Iqbal", email="hamza.iqbal@gmail.com",
                       phone="0301-2223334", status="Shortlisted"))
    c2 = add(Candidate(job_posting=job1, full_name="Fatima Noor", email="fatima.noor@gmail.com",
                       phone="0322-5556667", status="Applied"))
    c3 = add(Candidate(job_posting=job2, full_name="Zain Abbas", email="zain.abbas@gmail.com",
                       phone="0335-7778889", status="Shortlisted"))
    add(Interview(candidate=c1, interviewer=ali, interview_date=date(2026, 11, 18), mode="In Person", result="Pending"))
    add(Interview(candidate=c3, interviewer=ayesha, interview_date=date(2026, 11, 19), mode="Online", result="Pending"))
    add(Interview(candidate=c2, interviewer=ali, interview_date=date(2026, 11, 25), mode="Online", result="Pending"))

    db.session.commit()
    print("Sample data added successfully.")


# ---------------------------------------------------------------------------
# Extra sales data for the Analytics page
# ---------------------------------------------------------------------------
# One row per sales order: (month, day, client key, [(product SKU, quantity), ...], cancelled?)
SALES_2026 = [
    (1, 8, "crescent", [("DL-5440", 1), ("SW-AV1", 10)], False),
    (1, 19, "green", [("DL-MON24", 3), ("ST-A4", 40)], False),
    (1, 27, "indus", [("SW-O365", 12), ("ST-PEN", 20)], False),
    (2, 6, "metro", [("DL-MON24", 4), ("SW-AV1", 8)], False),
    (2, 15, "lyallpur", [("DL-5440", 1), ("ST-A4", 60)], False),
    (2, 24, "capital", [("SW-O365", 5)], True),
    (3, 10, "multan", [("ST-A4", 50), ("ST-FILE", 30)], False),
    (3, 22, "seabreeze", [("SW-AV1", 12), ("ST-PEN", 25)], False),
    (4, 5, "punjab", [("HP-LP", 2), ("ST-A4", 80)], False),
    (4, 18, "green", [("DL-MON24", 4), ("SW-AV1", 10)], False),
    (4, 28, "indus", [("ST-FILE", 40)], False),
    (5, 7, "crescent", [("DL-5440", 2), ("DL-MON24", 2)], False),
    (5, 16, "capital", [("HP-LP", 3), ("SW-O365", 4)], False),
    (5, 29, "metro", [("SW-AV1", 15), ("ST-A4", 60)], False),
    (6, 3, "lyallpur", [("DL-5440", 3), ("HP-LP", 2)], False),
    (6, 12, "indus", [("DL-5440", 2), ("SW-O365", 5)], False),
    (6, 21, "crescent", [("DL-5440", 1), ("DL-MON24", 3)], False),
    (6, 28, "green", [("HP-LP", 2), ("ST-A4", 50)], False),
    (7, 9, "multan", [("DL-MON24", 3), ("SW-AV1", 10)], False),
    (7, 24, "seabreeze", [("HP-LP", 2), ("ST-PEN", 30)], False),
    (7, 30, "punjab", [("ST-A4", 40)], True),
    (8, 6, "capital", [("DL-MON24", 4), ("ST-FILE", 30)], False),
    (8, 20, "metro", [("SW-O365", 6), ("SW-AV1", 8)], False),
    (9, 4, "crescent", [("DL-5440", 2), ("SW-AV1", 10)], False),
    (9, 17, "indus", [("HP-LP", 3), ("SW-O365", 4)], False),
    (9, 26, "green", [("ST-A4", 80), ("ST-FILE", 40)], False),
    (10, 3, "lyallpur", [("DL-5440", 2), ("DL-MON24", 2)], False),
    (10, 14, "punjab", [("HP-LP", 3), ("SW-AV1", 12)], False),
    (10, 28, "multan", [("SW-O365", 4), ("ST-PEN", 20)], False),
    (11, 2, "crescent", [("DL-5440", 1), ("SW-AV1", 10)], False),
    (11, 6, "seabreeze", [("DL-MON24", 3), ("ST-A4", 50)], False),
    (11, 9, "capital", [("HP-LP", 2), ("SW-O365", 5)], False),
]

PAYMENT_METHODS = ["Bank Transfer", "Card", "Cash", "Bank Transfer", "Card",
                   "Cash", "Bank Transfer", "Card", "Cheque"]


def seed_sales_data():
    """
    Adds about 30 sales orders (Jan - Nov 2026) with invoices, payments and monthly
    expenses, so the Analytics page has enough data for its charts.
    It runs only once: if order SO-2026-003 already exists, nothing is added.
    """
    if not User.query.first() or SalesOrder.query.filter_by(order_no="SO-2026-003").first():
        return

    def category(name, description):
        return ProductCategory.query.filter_by(name=name).first() or add(
            ProductCategory(name=name, description=description))

    def supplier(name):
        return Supplier.query.filter_by(name=name).first()

    def product(sku, **fields):
        return Product.query.filter_by(sku=sku).first() or add(Product(sku=sku, **fields))

    def client(company_name, **fields):
        return Client.query.filter_by(company_name=company_name).first() or add(
            Client(company_name=company_name, **fields))

    electronics = category("Electronics", "Laptops, monitors, accessories")
    stationery = category("Stationery", "Paper, pens, files")
    software = category("Software Licenses", "Yearly software subscriptions")

    products = {
        "DL-5440": product("DL-5440", name="Dell Latitude 5440", category=electronics,
                           supplier=supplier("Dell Pakistan"), unit_price=245000, stock_quantity=12),
        "DL-MON24": product("DL-MON24", name="Dell 24 inch Monitor", category=electronics,
                            supplier=supplier("Dell Pakistan"), unit_price=48000, stock_quantity=20),
        "ST-A4": product("ST-A4", name="A4 Paper Rim", category=stationery,
                         supplier=supplier("Office Mart"), unit_price=1800, stock_quantity=200),
        "HP-LP": product("HP-LP", name="Laser Printer", category=electronics,
                         supplier=supplier("Office Mart"), unit_price=70000, stock_quantity=6),
        "SW-AV1": product("SW-AV1", name="Antivirus (1 Year)", category=software,
                          unit_price=9500, stock_quantity=150),
        "SW-O365": product("SW-O365", name="Office 365 Business", category=software,
                           unit_price=28000, stock_quantity=80),
        "ST-PEN": product("ST-PEN", name="Ball Pen Box", category=stationery,
                          supplier=supplier("Paper World"), unit_price=1500, stock_quantity=120),
        "ST-FILE": product("ST-FILE", name="Office File Pack", category=stationery,
                           supplier=supplier("Paper World"), unit_price=2500, stock_quantity=90),
    }

    clients = {
        "crescent": client("Crescent Textiles", contact_person="Faisal Qureshi",
                           email="faisal@crescenttex.pk", city="Faisalabad"),
        "green": client("Green Valley Foods", contact_person="Hina Shah",
                        email="hina@greenvalley.pk", city="Lahore"),
        "metro": client("Metro Logistics", contact_person="Kamran Ali",
                        email="kamran@metrologistics.pk", city="Karachi"),
        "indus": client("Indus Pharma", contact_person="Nadia Akram", email="nadia@induspharma.pk",
                        phone="0312-4445556", city="Islamabad"),
        "capital": client("Capital Builders", contact_person="Omer Farooq", email="omer@capitalbuilders.pk",
                          phone="0345-1112223", city="Islamabad"),
        "multan": client("Multan Agro Traders", contact_person="Bilal Saeed", email="bilal@multanagro.pk",
                         phone="0306-7778889", city="Multan"),
        "punjab": client("Punjab Steel Works", contact_person="Imran Butt", email="imran@punjabsteel.pk",
                         phone="0322-3334445", city="Lahore"),
        "lyallpur": client("Lyallpur Weaving", contact_person="Asad Mehmood", email="asad@lyallpurweaving.pk",
                           phone="0301-6667778", city="Faisalabad"),
        "seabreeze": client("Sea Breeze Traders", contact_person="Sana Rauf", email="sana@seabreeze.pk",
                            phone="0333-9990001", city="Karachi"),
    }

    # ---- sales orders, invoices and payments ----
    paid_until = date(2026, 10, 31)   # invoices due before this date are paid (some are overdue)
    for number, (month, day, client_key, lines, cancelled) in enumerate(SALES_2026, start=3):
        order_date = date(2026, month, day)
        if cancelled:
            status = "Cancelled"
        else:
            status = "Delivered" if month <= 9 else ("Shipped" if month == 10 else "Pending")
        total = sum(products[sku].unit_price * qty for sku, qty in lines)
        order = add(SalesOrder(client=clients[client_key], order_no=f"SO-2026-{number:03d}",
                               order_date=order_date, total_amount=total, status=status))
        for sku, qty in lines:
            add(SalesOrderItem(sales_order=order, product=products[sku], quantity=qty,
                               unit_price=products[sku].unit_price))
        if cancelled:
            continue

        invoice_date = order_date + timedelta(days=1)
        due_date = invoice_date + timedelta(days=30)
        if due_date > paid_until:
            invoice_status = "Unpaid"
        else:
            invoice_status = "Overdue" if number % 9 == 0 else "Paid"
        invoice = add(Invoice(sales_order=order, invoice_no=f"INV-{1000 + number}", invoice_date=invoice_date,
                              due_date=due_date, amount=total, status=invoice_status))
        if invoice_status == "Paid":
            add(Payment(invoice=invoice, payment_date=invoice_date + timedelta(days=12), amount=total,
                        method=PAYMENT_METHODS[number % len(PAYMENT_METHODS)]))

    # ---- monthly expenses (Jan - Oct; November is in seed_database) ----
    departments = {d.code: d for d in Department.query.all()}
    rent = ExpenseCategory.query.filter_by(name="Office Rent").first()
    travel = ExpenseCategory.query.filter_by(name="Travel").first()
    utilities = ExpenseCategory.query.filter_by(name="Utilities").first()
    fees = ExpenseCategory.query.filter_by(name="Professional Fees").first() or add(
        ExpenseCategory(name="Professional Fees", description="Audit, legal and consultancy"))

    for month in range(1, 11):
        month_name = date(2026, month, 1).strftime("%B")
        if "HR" in departments and rent:
            add(Expense(department=departments["HR"], category=rent, amount=350000,
                        expense_date=date(2026, month, 1), description=f"{month_name} rent"))
        if "SAL" in departments and travel:
            add(Expense(department=departments["SAL"], category=travel, amount=38000 + (month % 3) * 7000,
                        expense_date=date(2026, month, 18), description=f"Client visits in {month_name}"))
        if "IT" in departments and utilities:
            add(Expense(department=departments["IT"], category=utilities, amount=27000 + (month % 2) * 3000,
                        expense_date=date(2026, month, 2), description=f"{month_name} internet bill"))
        if "FIN" in departments and month % 3 == 0:
            add(Expense(department=departments["FIN"], category=fees, amount=42000,
                        expense_date=date(2026, month, 25), description="Quarterly audit fee"))

    db.session.commit()
    print("Sales data for the Analytics page added.")
