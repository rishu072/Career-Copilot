import os
from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

# Register routes
from auth import auth_bp
from routes import main_bp
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)

# Create database tables
with app.app_context():
    from db import init_db
    init_db()

# Error pages
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500

if __name__ == "__main__":
    app.run(debug=True)