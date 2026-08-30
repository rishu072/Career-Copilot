from functools import wraps
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from db import Session
from models import User

auth_bp = Blueprint("auth", __name__)


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if "user_id" in session:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        fullname = request.form.get("fullname", "").strip()
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not fullname or not username or not email or len(password) < 6:
            flash("Please fill all fields. Password must be 6+ characters.", "error")
            return render_template("signup.html", fullname=fullname, username=username, email=email)

        if password != confirm:
            flash("Passwords do not match.", "error")
            return render_template("signup.html", fullname=fullname, username=username, email=email)

        db = Session()
        try:
            if db.query(User).filter((User.username == username) | (User.email == email)).first():
                flash("Username or email already taken.", "error")
                return render_template("signup.html", fullname=fullname, username=username, email=email)

            user = User(fullname=fullname, username=username, email=email,
                        password_hash=generate_password_hash(password))
            db.add(user)
            db.commit()
            db.refresh(user)

            session["user_id"] = user.id
            session["username"] = user.username
            session["fullname"] = user.fullname
            flash("Account created successfully!", "success")
            return redirect(url_for("main.dashboard"))
        except Exception as e:
            db.rollback()
            flash(f"Error: {e}", "error")
            return render_template("signup.html")
        finally:
            db.close()

    return render_template("signup.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        db = Session()
        try:
            user = db.query(User).filter(User.username == username).first()
            if user and check_password_hash(user.password_hash, password):
                session["user_id"] = user.id
                session["username"] = user.username
                session["fullname"] = user.fullname
                flash(f"Welcome back, {user.fullname}!", "success")
                return redirect(url_for("main.dashboard"))
            flash("Invalid username or password.", "error")
            return render_template("login.html", username=username)
        finally:
            db.close()

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
