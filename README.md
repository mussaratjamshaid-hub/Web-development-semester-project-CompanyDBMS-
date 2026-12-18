# Company Database Management System (Flask)

A web application to manage the data of a company: branches, departments, employees,
attendance, leave, payroll, projects, clients, sales, inventory, finance, assets,
training and recruitment.

It is built for the **Web Engineering (CSE601330)** Flask project and covers:
routing, view functions, Jinja2 template inheritance, SQLAlchemy ORM with **49 related tables**,
full CRUD, server-side validation, sessions, cookies, flash messages and the
Post/Redirect/Get (PRG) pattern.

---

## 1. Technologies

| Part | Technology |
|------|------------|
| Back end | Python 3, Flask |
| Database | SQLite (file `instance/company.db`) |
| ORM | Flask-SQLAlchemy / SQLAlchemy |
| Front end | HTML, CSS, Jinja2 templates |

---

## 2. Folder structure

```
CompanyDBMS/
|-- app.py                 # Flask app: config, routes, validation, sessions, cookies
|-- analytics.py           # numbers + chart shapes for the Analytics page
|-- seed_data.py           # sample data added on first run
|-- requirements.txt       # Python packages
|-- README.md              # this file
|-- instance/              # company.db is created here automatically
|-- models/                # one file per table (49 model files)
|   |-- __init__.py        # imports (registers) all models + ALL_MODELS list
|   |-- base.py            # db object, AuditMixin, BaseModel (soft delete)
|   |-- employee.py
|   |-- department.py
|   |-- ... (47 more)
|-- templates/
|   |-- base.html          # main layout (top bar, sidebar, footer)  -> {% extends %}
|   |-- _flash.html        # flash messages (included in base.html)
|   |-- _icons.html        # inline SVG icon macros (sidebar, buttons)
|   |-- login.html, register.html, _register_form.html, profile.html
|   |-- dashboard.html, analytics.html, error.html
|   |-- crud/
|       |-- list.html      # Read (all records, search, pagination)
|       |-- detail.html    # Read (one record + audit fields + related records)
|       |-- form.html      # Create and Update (same form)
|       |-- trash.html     # Recycle Bin (soft-deleted records + restore)
|-- static/
    |-- style.css
```

---

## 3. Setup on Windows with VS Code

1. Install **Python 3.10 or newer** from https://www.python.org/downloads/
   During installation tick **"Add python.exe to PATH"**.
2. Install **VS Code** and the **Python** extension (by Microsoft).
3. Unzip `CompanyDBMS.zip`. In VS Code choose **File > Open Folder** and open the `CompanyDBMS` folder.
4. Open the terminal: **Terminal > New Terminal**.
5. Create a virtual environment:
   ```
   py -m venv venv
   ```
6. Activate it:
   - PowerShell: `venv\Scripts\Activate.ps1`
   - Command Prompt: `venv\Scripts\activate`

   If PowerShell says *"running scripts is disabled"*, run this once and try again:
   ```
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```
   You will see `(venv)` at the start of the terminal line when it is active.
7. Install the packages:
   ```
   pip install -r requirements.txt
   ```
8. Run the project:
   ```
   py app.py
   ```
   The browser opens automatically at **http://127.0.0.1:5000**.
   To stop the server press **Ctrl + C** in the terminal.

Tip: in VS Code press **Ctrl + Shift + P > Python: Select Interpreter** and choose the one inside `venv`.

---

## 4. Login accounts (sample data)

| Username | Password | Role | What they can do |
|----------|----------|------|------------------|
| admin | admin123 | admin | everything, including delete, restore and managing users |
| staff | staff123 | staff | add, view and edit records (no delete) |

New users can also sign up on the **Register** page (they get the `staff` role).

---

## 5. Seed (sample) data

The first time you run `py app.py`:
1. `db.create_all()` creates all 49 tables in `instance/company.db`.
2. `seed_data.py` adds about 150 sample records (company, branches, employees, projects, orders ...).
3. `seed_sales_data()` adds about 30 more sales orders (Jan - Nov 2026) with invoices, payments and
   monthly expenses, so the Analytics page has charts to show. It runs only once, and it is also
   added to an existing `company.db` the next time you start the app.

**Reset the database:** stop the server, delete `instance/company.db`, and run `py app.py` again.

Environment variable (optional): `SECRET_KEY` - the secret used to sign the session cookie.
If it is not set, a development key is used.

---

## 6. Features and where to find them in the code

| Requirement | How it is done |
|-------------|----------------|
| 40+ tables | 49 models in the `models/` folder, one file each |
| Primary keys | `id` column in `BaseModel` (every table gets it) |
| Foreign keys + relationships | `db.ForeignKey(...)` and `db.relationship(..., back_populates=...)` in each model |
| Audit fields | `AuditMixin` in `models/base.py`: created_by, created_at, updated_by, updated_at, deleted_by, deleted_at, is_deleted |
| Soft delete | `soft_delete()` sets `is_deleted=True`, `deleted_by`, `deleted_at`. Lists use `Model.active()` so deleted rows are hidden. Recycle Bin shows them and admin can **Restore** |
| Routes + converters | `/table/<string:table_name>/<int:record_id>` in `app.py` |
| HTTP methods | GET for pages, POST for create/edit/delete/restore/logout |
| Template inheritance | every page uses `{% extends "base.html" %}` and `{% block content %}` |
| Server-side validation | `validate_form()` in `app.py`: required, type, length, min/max, choices, email, phone, foreign key exists, unique, date order, business rules |
| Business rules | `Payroll.extra_validation` (no duplicate month, deductions limit), `Payroll.before_save` (net salary auto), `LeaveRequest.extra_validation` (max leave days) |
| Sessions | login stores `user_id`, `username`, `role` in `session`; "Recently opened" tables are kept in the session |
| Cookies | `remember_username` cookie (Remember me) and `theme` cookie (Dark/Light mode) |
| Flash messages | `flash()` in routes, shown by `templates/_flash.html` |
| PRG pattern | after every successful POST the route does `return redirect(...)` |
| Passwords | stored as hashes with `werkzeug.security` (never plain text) |
| Activity log | every login, create, update, delete and restore is saved in `activity_logs` |
| Analytics | `/analytics` page: KPI cards, monthly revenue line chart, payment and invoice donuts, revenue by category/city, top 5 products, expenses by department. Calculated live in `analytics.py`, drawn as SVG (no JavaScript library, works offline) |
| Dark / light mode | dark is the default; the `theme` cookie (sun/moon button in the top bar) switches `<body>` between `theme-dark` and `theme-light`. `static/style.css` only changes CSS variables, so every page and chart switches colours. Also available on the login page |

### Routes

| URL | Method | Purpose |
|-----|--------|---------|
| `/login`, `/register`, `/logout` | GET/POST, GET/POST, POST | authentication |
| `/dashboard` | GET | counts of all tables + recent activity |
| `/analytics` | GET | charts and KPIs from sales, payments, invoices, expenses |
| `/profile` | GET/POST | view account, change password |
| `/toggle-theme` | POST | switch dark/light (cookie) |
| `/table/<table_name>/` | GET | list + search + pagination |
| `/table/<table_name>/new` | GET/POST | create |
| `/table/<table_name>/<id>` | GET | view one record |
| `/table/<table_name>/<id>/edit` | GET/POST | update |
| `/table/<table_name>/<id>/delete` | POST | soft delete (admin) |
| `/table/<table_name>/trash` | GET | recycle bin |
| `/table/<table_name>/<id>/restore` | POST | restore (admin) |

Example: `/table/employees/3/edit` edits employee number 3.

---

## 7. All 49 tables

**Organization**

1. `announcements` (Announcement)
2. `branches` (Branch)
3. `companies` (Company)
4. `departments` (Department)
5. `designations` (Designation)

**Human Resources**

6. `emergency_contacts` (EmergencyContact)
7. `employees` (Employee)
8. `employee_addresses` (EmployeeAddress)
9. `employee_skills` (EmployeeSkill)
10. `performance_reviews` (PerformanceReview)
11. `qualifications` (Qualification)
12. `skills` (Skill)

**Attendance & Leave**

13. `attendances` (Attendance)
14. `employee_shifts` (EmployeeShift)
15. `holidays` (Holiday)
16. `leave_requests` (LeaveRequest)
17. `leave_types` (LeaveType)
18. `shifts` (Shift)

**Payroll**

19. `bonuses` (Bonus)
20. `loans` (Loan)
21. `payrolls` (Payroll)
22. `salary_structures` (SalaryStructure)

**Clients & Sales**

23. `clients` (Client)
24. `sales_orders` (SalesOrder)
25. `sales_order_items` (SalesOrderItem)

**Projects**

26. `projects` (Project)
27. `project_assignments` (ProjectAssignment)
28. `tasks` (Task)
29. `time_sheets` (TimeSheet)

**Inventory & Purchasing**

30. `inventory_stocks` (InventoryStock)
31. `products` (Product)
32. `product_categories` (ProductCategory)
33. `purchase_orders` (PurchaseOrder)
34. `purchase_order_items` (PurchaseOrderItem)
35. `suppliers` (Supplier)
36. `warehouses` (Warehouse)

**Finance**

37. `expenses` (Expense)
38. `expense_categories` (ExpenseCategory)
39. `invoices` (Invoice)
40. `payments` (Payment)

**Assets & Training**

41. `assets` (Asset)
42. `asset_assignments` (AssetAssignment)
43. `training_enrollments` (TrainingEnrollment)
44. `training_programs` (TrainingProgram)

**Recruitment**

45. `candidates` (Candidate)
46. `interviews` (Interview)
47. `job_postings` (JobPosting)

**System**

48. `activity_logs` (ActivityLog)
49. `users` (User)

Many-to-many relationships are made with link tables:
`employee_skills` (employees <-> skills), `project_assignments` (projects <-> employees),
`training_enrollments` (training programs <-> employees).

---

## 8. How the generic CRUD works (short explanation)

Writing 4 routes for each of 49 tables would mean almost 200 copies of the same code.
Instead, the routes take the table name from the URL:

1. `MODEL_REGISTRY` maps the table name to the model class (`"employees"` -> `Employee`).
2. `get_form_fields(model)` reads the model's columns and builds the form fields
   (text, number, date, dropdown for foreign keys and choices).
3. `crud/form.html` loops over these fields, so one template works for every table.
4. `validate_form()` checks the submitted data on the server before saving.

---

## 9. Viva demo plan (about 10 minutes)

1. **Run**: `py app.py` -> browser opens. Show the `instance/company.db` file was created.
2. **Login** as `admin`, tick *Remember my username*. Show the flash message.
3. **Dashboard**: 49 tables, grouped by module, with record counts. Click **Open Analytics** to show the charts.
4. **Models**: open `models/base.py` (BaseModel + AuditMixin) and `models/employee.py`
   (columns, foreign keys, relationships).
5. **Create**: Employees > Add New. First press *Create Record* with an empty form ->
   server-side errors. Then fill it correctly -> redirect to the detail page (PRG) + success message.
6. **Read**: list page, search box, pagination; open a record to show audit fields and related records.
7. **Update**: Edit the employee, change salary -> `updated_by` and `updated_at` are filled.
8. **Delete**: Delete -> record disappears from the list but appears in the **Recycle Bin**
   with `deleted_by` / `deleted_at`. Click **Restore**.
9. **Business rule**: Leave Requests > Add, choose *Sick Leave* for 15 days -> error.
10. **Cookies**: click the sun/moon button to switch to light mode, log out -> login page still remembers the username.
    (Browser DevTools > Application > Cookies shows `session`, `theme`, `remember_username`.)
11. **Roles**: log in as `staff` -> no Delete buttons, cannot manage users.

---

## 10. Acknowledgement

Flask, Flask-SQLAlchemy and Werkzeug are open-source libraries. The project structure follows
the patterns taught in the course (Weeks 5-8).
