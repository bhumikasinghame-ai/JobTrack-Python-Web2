import sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"
DB_NAME = "jobtrack.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                application_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Applied',
                notes TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter all details. Password must be at least 6 characters.", "danger")
            return render_template("register.html")
        try:
            with get_db() as db:
                db.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, generate_password_hash(password))
                )
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("This email is already registered.", "danger")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    search = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    query = "SELECT * FROM applications WHERE user_id = ?"
    params = [session["user_id"]]
    if search:
        query += " AND (company LIKE ? OR role LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])
    if status:
        query += " AND status = ?"
        params.append(status)
    query += " ORDER BY application_date DESC, id DESC"

    with get_db() as db:
        applications = db.execute(query, params).fetchall()
        counts = db.execute("""
            SELECT COUNT(*) AS total,
                   SUM(CASE WHEN status='Applied' THEN 1 ELSE 0 END) AS applied,
                   SUM(CASE WHEN status='Interview' THEN 1 ELSE 0 END) AS interview,
                   SUM(CASE WHEN status='Selected' THEN 1 ELSE 0 END) AS selected,
                   SUM(CASE WHEN status='Rejected' THEN 1 ELSE 0 END) AS rejected
            FROM applications WHERE user_id = ?
        """, (session["user_id"],)).fetchone()
    return render_template("dashboard.html", applications=applications, counts=counts,
                           search=search, selected_status=status)


@app.route("/add", methods=["GET", "POST"])
@login_required
def add_application():
    if request.method == "POST":
        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        date = request.form.get("application_date", "").strip()
        status = request.form.get("status", "Applied")
        notes = request.form.get("notes", "").strip()
        allowed = {"Applied", "Interview", "Selected", "Rejected"}
        if not company or not role or not date or status not in allowed:
            flash("Please complete the required fields.", "danger")
        else:
            with get_db() as db:
                db.execute("""
                    INSERT INTO applications
                    (user_id, company, role, application_date, status, notes)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (session["user_id"], company, role, date, status, notes))
            flash("Application added successfully.", "success")
            return redirect(url_for("dashboard"))
    return render_template("application_form.html", application=None, page_title="Add Application")


@app.route("/edit/<int:application_id>", methods=["GET", "POST"])
@login_required
def edit_application(application_id):
    with get_db() as db:
        application = db.execute(
            "SELECT * FROM applications WHERE id=? AND user_id=?",
            (application_id, session["user_id"])
        ).fetchone()
        if application is None:
            flash("Application not found.", "danger")
            return redirect(url_for("dashboard"))
        if request.method == "POST":
            company = request.form.get("company", "").strip()
            role = request.form.get("role", "").strip()
            date = request.form.get("application_date", "").strip()
            status = request.form.get("status", "Applied")
            notes = request.form.get("notes", "").strip()
            allowed = {"Applied", "Interview", "Selected", "Rejected"}
            if not company or not role or not date or status not in allowed:
                flash("Please complete the required fields.", "danger")
            else:
                db.execute("""
                    UPDATE applications
                    SET company=?, role=?, application_date=?, status=?, notes=?
                    WHERE id=? AND user_id=?
                """, (company, role, date, status, notes, application_id, session["user_id"]))
                flash("Application updated.", "success")
                return redirect(url_for("dashboard"))
    return render_template("application_form.html", application=application, page_title="Edit Application")


@app.route("/delete/<int:application_id>", methods=["POST"])
@login_required
def delete_application(application_id):
    with get_db() as db:
        db.execute("DELETE FROM applications WHERE id=? AND user_id=?",
                   (application_id, session["user_id"]))
    flash("Application deleted.", "info")
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
