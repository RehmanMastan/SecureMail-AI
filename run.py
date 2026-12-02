
import os

from flask import Flask, render_template
from dotenv import load_dotenv

from backend.routes.auth_routes import auth_bp
from backend.services.auth_service import initialize_database


# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static"
)

# Secret key for session security
app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is missing from your .env file")


# Initialize database
initialize_database()

# Register authentication routes
app.register_blueprint(auth_bp)


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
