
import re

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from backend.services.auth_service import (
    register_user,
    get_user_by_email,
    verify_password
)


# Create authentication blueprint
auth_bp = Blueprint("auth", __name__)


# REGISTER
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Check empty fields
        if not name or not email or not password or not confirm_password:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("auth.register"))

        # Validate email
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Enter a valid email address.", "error")
            return redirect(url_for("auth.register"))

        # Check password length
        if len(password) < 8:
            flash("Password must be at least 8 characters.", "error")
            return redirect(url_for("auth.register"))

        # Confirm password
        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("auth.register"))

        # Register user
        success = register_user(name, email, password)

        if success:
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for("auth.login"))

        flash("Email is already registered.", "error")

    return render_template("register.html")


# LOGIN
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Please enter your email and password.", "error")
            return redirect(url_for("auth.login"))

        user = get_user_by_email(email)

        if user and verify_password(user, password):

            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            flash("Login successful!", "success")
            return redirect(url_for("home"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


# LOGOUT
@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("You have logged out successfully.", "success")

    return redirect(url_for("home"))
