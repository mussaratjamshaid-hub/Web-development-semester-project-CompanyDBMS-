"""
Company Database Management System
==================================
Main Flask application file.

Run the project with:
    py app.py
The browser opens automatically at http://127.0.0.1:5000

What this file contains (top to bottom):
    1. App configuration
    2. Helper functions (form fields, validation, activity log)
    3. Authentication routes (register, login, logout, profile)  -> sessions + cookies
    4. Dashboard + Analytics (charts, see analytics.py)
    5. Generic CRUD routes for all 49 tables                     -> Create, Read, Update, Soft Delete
    6. Error pages
    7. Database setup + starting the server
"""
import os
import re
import threading
import webbrowser
from datetime import date, datetime, time, timedelta

from flask import (Flask, abort, flash, make_response, redirect, render_template,
                   request, session, url_for)
from sqlalchemy import inspect, or_
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

# Importing the models package registers ALL tables with SQLAlchemy.
from analytics import build_analytics, short_money, short_number
from models import ALL_MODELS, ActivityLog, Expense, Invoice, Payment, SalesOrder, User, db
from seed_data import seed_database, seed_sales_data

# ---------------------------------------------------------------------------
# 1. App configuration
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")   # needed for sessions
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///company.db"   # file is created in the instance/ folder
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(hours=2)    # login session expires after 2 hours

db.init_app(app)

# Dictionary to find a model from its table name, e.g. "employees" -> Employee
MODEL_REGISTRY = {model.__tablename__: model for model in ALL_MODELS}

AUDIT_FIELDS = ["created_by", "created_at", "updated_by", "updated_at",
                "deleted_by", "deleted_at", "is_deleted"]
HIDDEN_FIELDS = set(AUDIT_FIELDS) | {"id", "password_hash"}   # never shown in forms
PER_PAGE = 10                                                  # rows per page on list pages

# Pairs of fields where the second value must not be smaller than the first one
ORDERED_FIELD_PAIRS = [
    ("start_date", "end_date"),
    ("check_in", "check_out"),
    ("invoice_date", "due_date"),
    ("assigned_date", "return_date"),
    ("min_salary", "max_salary"),
]

EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
PHONE_PATTERN = re.compile(r"^\+?[0-9\- ]{7,20}$")
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")

# Pages that can be opened without logging in
PUBLIC_ENDPOINTS = {"login", "register", "static", "toggle_theme"}


# ---------------------------------------------------------------------------
# 2. Helper functions
# ---------------------------------------------------------------------------
def current_username():
    """Username of the logged-in user (saved in the session at login)."""
    return session.get("username", "system")


def is_admin():
    return session.get("role") == "admin"


def make_label(column_name):
    """'first_name' -> 'First Name', 'department_id' -> 'Department'."""
    if column_name.endswith("_id"):
        column_name = column_name[:-3]
    return column_name.replace("_", " ").title()


def get_model_or_404(table_name):
    model = MODEL_REGISTRY.get(table_name)
    if model is None:
        abort(404)
    return model


def get_record_or_404(model, record_id, include_deleted=False):
    record = db.session.get(model, record_id)
    if record is None or (record.is_deleted and not include_deleted):
        abort(404)
    return record


def get_form_fields(model, with_options=True):
    """
    Reads the columns of a model and returns a list of dictionaries that
    describe each form field (name, label, input type, required, options ...).
    This is how ONE form template can work for ALL 49 tables.
    """
    fields = []
    for column in model.__table__.columns:
        if column.name in HIDDEN_FIELDS or not column.info.get("form", True):
            continue

        field = {
            "name": column.name,
            "label": make_label(column.name),
            "column": column,
            "required": not column.nullable,
            "choices": column.info.get("choices"),
            "min": column.info.get("min"),
            "max": column.info.get("max"),
            "max_length": getattr(column.type, "length", None),
            "fk_model": None,     # parent model if this is a foreign key
            "fk_table": None,     # parent table name, e.g. "departments"
            "rel_name": None,     # relationship name, e.g. "department"
            "input_type": "text",
            "step": None,
            "options": [],
        }
        python_type = column.type.python_type

        if column.foreign_keys:
            # Foreign key -> dropdown filled with records of the parent table
            target_table = next(iter(column.foreign_keys)).target_fullname.split(".")[0]
            parent_model = MODEL_REGISTRY[target_table]
            field["fk_model"] = parent_model
            field["fk_table"] = target_table
            field["rel_name"] = column.name[:-3]
            field["input_type"] = "select"
            if with_options:
                parents = parent_model.active().order_by(parent_model.id).all()
                field["options"] = [(str(p.id), str(p)) for p in parents]
        elif field["choices"]:
            field["input_type"] = "select"
            field["options"] = [(choice, choice) for choice in field["choices"]]
        elif python_type is int:
            field["input_type"], field["step"] = "number", "1"
        elif python_type is float:
            field["input_type"], field["step"] = "number", "0.01"
        elif python_type is date:
            field["input_type"] = "date"
        elif python_type is time:
            field["input_type"] = "time"
        elif isinstance(column.type, db.Text):
            field["input_type"] = "textarea"
        elif "email" in column.name:
            field["input_type"] = "email"
        elif "phone" in column.name:
            field["input_type"] = "tel"

        fields.append(field)
    return fields


def to_form_value(value):
    """Convert a Python value into text that an HTML input understands."""
    if value is None:
        return ""
    if isinstance(value, time):
        return value.strftime("%H:%M")
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def default_form_values(model):
    """Default values for a new (empty) form, e.g. status = 'Pending'."""
    values = {}
    for field in get_form_fields(model, with_options=False):
        default = field["column"].default
        if default is not None and not callable(default.arg):
            values[field["name"]] = to_form_value(default.arg)
    return values


def parse_value(raw, python_type):
    """Convert text from the form into the correct Python type. Raises ValueError if wrong."""
    if python_type is int:
        return int(raw)
    if python_type is float:
        return float(raw)
    if python_type is date:
        return datetime.strptime(raw, "%Y-%m-%d").date()
    if python_type is time:
        for fmt in ("%H:%M", "%H:%M:%S"):
            try:
                return datetime.strptime(raw, fmt).time()
            except ValueError:
                pass
        raise ValueError("invalid time")
    return raw


def validate_form(model, form, record=None):
    """
    SERVER-SIDE VALIDATION (works even if someone removes the HTML 'required' attributes).
    Returns (clean_data, errors). If errors is empty the data is safe to save.
    """
    data, errors = {}, {}

    for field in get_form_fields(model, with_options=False):
        name, label, column = field["name"], field["label"], field["column"]
        raw = form.get(name, "").strip()

        # 1. Required check
        if raw == "":
            if field["required"]:
                errors[name] = f"{label} is required."
            data[name] = None
            continue

        # 2. Type check (number, date, time)
        try:
            value = parse_value(raw, column.type.python_type)
        except ValueError:
            errors[name] = f"{label} has an invalid value."
            continue

        # 3. Length check for text
        if isinstance(value, str) and field["max_length"] and len(value) > field["max_length"]:
            errors[name] = f"{label} must be at most {field['max_length']} characters."
        # 4. Min / max check for numbers
        elif field["min"] is not None and value < field["min"]:
            errors[name] = f"{label} must be at least {field['min']}."
        elif field["max"] is not None and value > field["max"]:
            errors[name] = f"{label} must be at most {field['max']}."
        # 5. Allowed choices
        elif field["choices"] and value not in field["choices"]:
            errors[name] = f"Please select a valid {label}."
        # 6. Email and phone format
        elif "email" in name and not EMAIL_PATTERN.match(value):
            errors[name] = "Please enter a valid email address."
        elif "phone" in name and not PHONE_PATTERN.match(value):
            errors[name] = "Phone may contain only digits, spaces, + and - (7 to 20 characters)."
        # 7. Foreign key must point to an existing, not-deleted record
        elif field["fk_model"] is not None:
            parent = db.session.get(field["fk_model"], value)
            if parent is None or parent.is_deleted:
                errors[name] = f"Selected {label} does not exist."
        # 8. Unique check (e.g. email, employee code)
        elif column.unique:
            query = model.query.filter(getattr(model, name) == value)
            if record is not None:
                query = query.filter(model.id != record.id)
            if query.first():
                errors[name] = f"This {label} is already used by another record."

        data[name] = value

    # 9. Second value must not be smaller than the first (end_date >= start_date ...)
    for first, second in ORDERED_FIELD_PAIRS:
        if data.get(first) is not None and data.get(second) is not None and data[second] < data[first]:
            errors[second] = f"{make_label(second)} cannot be before {make_label(first)}."

    # 10. Extra business rules written inside the model (see Payroll, LeaveRequest)
    if not errors:
        errors.update(model.extra_validation(data, record))

    return data, errors


def display_value(record, field):
    """Nice text for a value in tables: dates formatted, foreign keys show the parent name."""
    if field["rel_name"]:
        parent = getattr(record, field["rel_name"])
        return str(parent) if parent is not None else "-"
    value = getattr(record, field["name"])
    if value is None or value == "":
        return "-"
    if isinstance(value, float):
        return f"{value:,.2f}"
    if isinstance(value, datetime):
        return value.strftime("%d %b %Y, %I:%M %p")
    if isinstance(value, date):
        return value.strftime("%d %b %Y")
    if isinstance(value, time):
        return value.strftime("%I:%M %p")
    return value


def get_child_records(record):
    """For the detail page: list related child records (one-to-many relationships)."""
    children = []
    for relation in inspect(type(record)).relationships:
        if relation.uselist:
            child_model = relation.mapper.class_
            items = [child for child in getattr(record, relation.key) if not child.is_deleted]
            children.append({"label": child_model.__label__, "table": child_model.__tablename__, "items": items})
    return children


def log_activity(action, table_name, record_id=None, details=None):
    """Save a row in the activity_logs table."""
    log = ActivityLog(action=action, table_name=table_name, record_id=record_id,
                      details=details, user_id=session.get("user_id"), created_by=current_username())
    db.session.add(log)
    db.session.commit()


def remember_recent_table(table_name):
    """SESSION example: remember the last 5 tables the user opened."""
    recent = session.get("recent_tables", [])
    if table_name in recent:
        recent.remove(table_name)
    recent.insert(0, table_name)
    session["recent_tables"] = recent[:5]


def can_edit(model):
    """True if the logged-in user may add/edit records of this model."""
    return not model.__readonly__ and (is_admin() or not model.__admin_only__)


def model_info(model):
    """Small dictionary with model details that templates need."""
    return {"table": model.__tablename__, "label": model.__label__,
            "group": model.__group__, "can_edit": can_edit(model)}


# Make these helpers usable inside Jinja2 templates
app.jinja_env.globals.update(display_value=display_value)
app.jinja_env.filters["money"] = short_money      # {{ 1250000 | money }}  -> Rs 1.3M
app.jinja_env.filters["short"] = short_number     # {{ 1250000 | short }}  -> 1.3M


@app.context_processor
def inject_common_data():
    """Variables available in EVERY template (sidebar, theme cookie, role)."""
    nav_groups = {}
    for model in ALL_MODELS:
        nav_groups.setdefault(model.__group__, []).append(model_info(model))
    return {
        "nav_groups": nav_groups,
        "theme": "light" if request.cookies.get("theme") == "light" else "dark",   # COOKIE example (dark by default)
        "is_admin": is_admin(),
        "table_count": len(ALL_MODELS),
    }


@app.before_request
def require_login():
    """Every page except login/register needs a logged-in user."""
    if request.endpoint is None or request.endpoint in PUBLIC_ENDPOINTS:
        return None
    if "user_id" not in session:
        flash("Please log in to continue.", "warning")
        return redirect(url_for("login", next=request.path))
    return None


def safe_next_url(target):
    """Only allow redirects to pages inside this website."""
    if target and target.startswith("/") and not target.startswith("//"):
        return target
    return url_for("dashboard")


# ---------------------------------------------------------------------------
# 3. Authentication: register, login, logout, profile
# ---------------------------------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    # Visitors can register themselves. A logged-in user may add users only if they are an admin.
    if "user_id" in session and not is_admin():
        flash("Only an admin can add new users.", "danger")
        return redirect(url_for("dashboard"))
    values, errors = {}, {}
    if request.method == "POST":
        values = request.form
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        full_name = request.form.get("full_name", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not USERNAME_PATTERN.match(username):
            errors["username"] = "Username must be 3-30 letters, numbers or underscore."
        elif User.query.filter_by(username=username).first():
            errors["username"] = "This username is already taken."
        if not EMAIL_PATTERN.match(email):
            errors["email"] = "Please enter a valid email address."
        elif User.query.filter_by(email=email).first():
            errors["email"] = "This email is already registered."
        if len(full_name) < 3:
            errors["full_name"] = "Full name must be at least 3 characters."
        if len(password) < 6:
            errors["password"] = "Password must be at least 6 characters."
        elif password != confirm:
            errors["confirm_password"] = "Passwords do not match."

        if not errors:
            user = User(username=username, email=email, full_name=full_name, role="staff",
                        password_hash=generate_password_hash(password, method="pbkdf2:sha256"))
            user.created_by = current_username() if "user_id" in session else username
            db.session.add(user)
            db.session.commit()
            log_activity("CREATE", "users", user.id, f"Account '{username}' registered")
            flash("Account created successfully.", "success")
            # PRG: Post -> Redirect -> Get
            if "user_id" in session:
                return redirect(url_for("list_records", table_name="users"))
            return redirect(url_for("login"))
        flash("Please fix the errors in the form.", "danger")
    return render_template("register.html", values=values, errors=errors), (400 if errors else 200)


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username, is_deleted=False).first()

        if not username or not password:
            flash("Username and password are required.", "danger")
        elif user is None or not check_password_hash(user.password_hash, password):
            flash("Invalid username or password.", "danger")
        else:
            # SESSION: store who is logged in
            session.clear()
            session.permanent = True
            session["user_id"] = user.id
            session["username"] = user.username
            session["full_name"] = user.full_name
            session["role"] = user.role
            log_activity("LOGIN", "users", user.id, "User logged in")
            flash(f"Welcome back, {user.full_name}!", "success")

            # COOKIE: remember the username for next time (if checkbox ticked)
            response = make_response(redirect(safe_next_url(request.args.get("next"))))
            if request.form.get("remember_me"):
                response.set_cookie("remember_username", username, max_age=30 * 24 * 3600,
                                    httponly=True, samesite="Lax")
            else:
                response.delete_cookie("remember_username")
            return response
        return render_template("login.html", username=username), 401

    return render_template("login.html", username=request.cookies.get("remember_username", ""))


@app.route("/logout", methods=["POST"])
def logout():
    log_activity("LOGOUT", "users", session.get("user_id"), "User logged out")
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = get_record_or_404(User, session["user_id"])
    errors = {}
    if request.method == "POST":
        current = request.form.get("current_password", "")
        new = request.form.get("new_password", "")
        confirm = request.form.get("confirm_password", "")
        if not check_password_hash(user.password_hash, current):
            errors["current_password"] = "Current password is wrong."
        if len(new) < 6:
            errors["new_password"] = "New password must be at least 6 characters."
        elif new != confirm:
            errors["confirm_password"] = "Passwords do not match."
        if not errors:
            user.password_hash = generate_password_hash(new, method="pbkdf2:sha256")
            user.mark_updated(current_username())
            db.session.commit()
            log_activity("UPDATE", "users", user.id, "Password changed")
            flash("Password changed successfully.", "success")
            return redirect(url_for("profile"))   # PRG
        flash("Please fix the errors in the form.", "danger")
    return render_template("profile.html", user=user, errors=errors), (400 if errors else 200)


@app.route("/toggle-theme", methods=["POST"])
def toggle_theme():
    """COOKIE example: save light/dark theme choice in the browser for 1 year."""
    new_theme = "dark" if request.cookies.get("theme") == "light" else "light"
    response = make_response(redirect(safe_next_url(request.form.get("next"))))
    response.set_cookie("theme", new_theme, max_age=365 * 24 * 3600, samesite="Lax")
    return response


# ---------------------------------------------------------------------------
# 4. Dashboard
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    groups = {}
    total_records = 0
    for model in ALL_MODELS:
        count = model.active().count()
        total_records += count
        info = model_info(model)
        info["count"] = count
        groups.setdefault(model.__group__, []).append(info)

    recent_logs = ActivityLog.active().order_by(ActivityLog.id.desc()).limit(8).all()
    recent_tables = [model_info(MODEL_REGISTRY[t]) for t in session.get("recent_tables", []) if t in MODEL_REGISTRY]
    return render_template("dashboard.html", groups=groups, total_records=total_records,
                           recent_logs=recent_logs, recent_tables=recent_tables)


@app.route("/analytics")
def analytics():
    """Charts and KPIs calculated live from sales orders, payments, invoices and expenses."""
    data = build_analytics(SalesOrder.active().all(), Payment.active().all(),
                           Invoice.active().all(), Expense.active().all())
    return render_template("analytics.html", a=data)


# ---------------------------------------------------------------------------
# 5. Generic CRUD routes (work for every table)
#    <string:table_name> and <int:record_id> are variable parts of the URL.
# ---------------------------------------------------------------------------
@app.route("/table/<string:table_name>/")
def list_records(table_name):
    """READ: list active (not deleted) records with search and pagination."""
    model = get_model_or_404(table_name)
    remember_recent_table(table_name)

    page = request.args.get("page", 1, type=int)
    search = request.args.get("q", "").strip()

    query = model.active()
    if search:
        text_columns = [getattr(model, c.name) for c in model.__table__.columns
                        if c.type.python_type is str and c.name not in HIDDEN_FIELDS]
        query = query.filter(or_(*[col.ilike(f"%{search}%") for col in text_columns]))

    pagination = query.order_by(model.id.desc()).paginate(page=page, per_page=PER_PAGE, error_out=False)
    fields = get_form_fields(model, with_options=False)[:5]   # show first 5 columns in the table
    return render_template("crud/list.html", model=model_info(model), fields=fields,
                           pagination=pagination, search=search, current_table=table_name)


@app.route("/table/<string:table_name>/<int:record_id>")
def view_record(table_name, record_id):
    """READ: one record with all its fields, audit fields and related child records."""
    model = get_model_or_404(table_name)
    record = get_record_or_404(model, record_id)
    return render_template("crud/detail.html", model=model_info(model), record=record,
                           fields=get_form_fields(model, with_options=False), audit_fields=AUDIT_FIELDS,
                           children=get_child_records(record), current_table=table_name)


def check_can_modify(model, table_name):
    """Returns a redirect response if the user is not allowed to change this table, else None."""
    if model.__readonly__:
        flash(f"{model.__label__} is read-only (records are created by the system).", "warning")
        return redirect(url_for("list_records", table_name=table_name))
    if model.__admin_only__ and not is_admin():
        flash("Only an admin can change this table.", "danger")
        return redirect(url_for("list_records", table_name=table_name))
    return None


@app.route("/table/<string:table_name>/new", methods=["GET", "POST"])
def create_record(table_name):
    """CREATE: show empty form (GET) and save a new record (POST)."""
    model = get_model_or_404(table_name)
    blocked = check_can_modify(model, table_name)
    if blocked:
        return blocked
    if model is User:
        return redirect(url_for("register"))   # users need a password, so we use the register form

    errors = {}
    values = default_form_values(model)
    if request.method == "POST":
        values = request.form
        data, errors = validate_form(model, request.form)
        if not errors:
            record = model(**data)
            record.mark_created(current_username())
            record.before_save()
            db.session.add(record)
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash("Could not save: a value conflicts with another record.", "danger")
            else:
                log_activity("CREATE", table_name, record.id, str(record))
                flash(f"New record added to {model.__label__}.", "success")
                return redirect(url_for("view_record", table_name=table_name, record_id=record.id))  # PRG
        else:
            flash("Please fix the errors in the form.", "danger")

    return render_template("crud/form.html", model=model_info(model), fields=get_form_fields(model),
                           values=values, errors=errors, record=None,
                           current_table=table_name), (400 if errors else 200)


@app.route("/table/<string:table_name>/<int:record_id>/edit", methods=["GET", "POST"])
def edit_record(table_name, record_id):
    """UPDATE: show filled form (GET) and save the changes (POST)."""
    model = get_model_or_404(table_name)
    blocked = check_can_modify(model, table_name)
    if blocked:
        return blocked
    record = get_record_or_404(model, record_id)

    errors = {}
    values = {f["name"]: to_form_value(getattr(record, f["name"]))
              for f in get_form_fields(model, with_options=False)}
    if request.method == "POST":
        values = request.form
        data, errors = validate_form(model, request.form, record=record)
        if not errors:
            for key, value in data.items():
                setattr(record, key, value)
            record.mark_updated(current_username())
            record.before_save()
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash("Could not save: a value conflicts with another record.", "danger")
            else:
                log_activity("UPDATE", table_name, record.id, str(record))
                flash(f"{model.__label__} record #{record.id} updated.", "success")
                return redirect(url_for("view_record", table_name=table_name, record_id=record.id))  # PRG
        else:
            flash("Please fix the errors in the form.", "danger")

    return render_template("crud/form.html", model=model_info(model), fields=get_form_fields(model),
                           values=values, errors=errors, record=record,
                           current_table=table_name), (400 if errors else 200)


@app.route("/table/<string:table_name>/<int:record_id>/delete", methods=["POST"])
def delete_record(table_name, record_id):
    """SOFT DELETE: the row stays in the database, only is_deleted becomes True."""
    model = get_model_or_404(table_name)
    blocked = check_can_modify(model, table_name)
    if blocked:
        return blocked
    if not is_admin():
        flash("Only an admin can delete records.", "danger")
        return redirect(url_for("view_record", table_name=table_name, record_id=record_id))
    record = get_record_or_404(model, record_id)
    if model is User and record.id == session.get("user_id"):
        flash("You cannot delete your own account.", "warning")
        return redirect(url_for("view_record", table_name=table_name, record_id=record_id))

    record.soft_delete(current_username())
    db.session.commit()
    log_activity("DELETE", table_name, record.id, str(record))
    flash(f"Record #{record.id} moved to the Recycle Bin.", "success")
    return redirect(url_for("list_records", table_name=table_name))   # PRG


@app.route("/table/<string:table_name>/trash")
def trash(table_name):
    """Recycle Bin: shows soft-deleted records of one table."""
    model = get_model_or_404(table_name)
    records = model.deleted().order_by(model.deleted_at.desc()).all()
    fields = get_form_fields(model, with_options=False)[:3]
    return render_template("crud/trash.html", model=model_info(model), records=records,
                           fields=fields, current_table=table_name)


@app.route("/table/<string:table_name>/<int:record_id>/restore", methods=["POST"])
def restore_record(table_name, record_id):
    """Undo a soft delete."""
    model = get_model_or_404(table_name)
    if not is_admin():
        flash("Only an admin can restore records.", "danger")
        return redirect(url_for("trash", table_name=table_name))
    record = get_record_or_404(model, record_id, include_deleted=True)
    if not record.is_deleted:
        flash("This record is not deleted.", "info")
        return redirect(url_for("view_record", table_name=table_name, record_id=record.id))
    record.restore(current_username())
    db.session.commit()
    log_activity("RESTORE", table_name, record.id, str(record))
    flash(f"Record #{record.id} restored.", "success")
    return redirect(url_for("view_record", table_name=table_name, record_id=record.id))   # PRG


# ---------------------------------------------------------------------------
# 6. Error pages
# ---------------------------------------------------------------------------
@app.errorhandler(404)
def page_not_found(error):
    return render_template("error.html", code=404, message="The page or record you are looking for was not found."), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return render_template("error.html", code=405, message="This action is not allowed with this method."), 405


# ---------------------------------------------------------------------------
# 7. Database setup + start the server
# ---------------------------------------------------------------------------
def init_database():
    """Create the instance folder, all 49 tables and the sample data."""
    os.makedirs(app.instance_path, exist_ok=True)
    with app.app_context():
        db.create_all()      # all models are already imported above, so all tables are created
        seed_database()
        seed_sales_data()    # extra Jan-Nov sales data for the Analytics page (added only once)


if __name__ == "__main__":
    init_database()
    url = "http://127.0.0.1:5000"
    # Debug mode restarts the app once (reloader). Open the browser only in the first process.
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        threading.Timer(1.5, lambda: webbrowser.open(url)).start()
        print(f"Opening {url} in your browser ...")
    app.run(debug=True)
