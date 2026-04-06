import os
from dotenv import load_dotenv

from flasgger import Swagger
from flask import Flask

from src.db import db
from src.routes import register_routes

# Load environment variables from .env file
load_dotenv()
                                                

def _build_database_uri():
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return database_url

    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST", "127.0.0.1")
    db_name = os.getenv("DB_NAME")

    if db_user and db_password and db_name:
        return f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}/{db_name}"

    # Default local fallback so the app can run without MySQL setup.
    return "sqlite:///finance.db"


def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = _build_database_uri()
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SWAGGER"] = {
        "title": "Finance Backend API",
        "uiversion": 3,
        "openapi": "3.0.2",
    }

    db.init_app(app)
    Swagger(app)
    register_routes(app)

    @app.route("/", methods=["GET"])
    def home():
        return "Finance Backend is running! Swagger at /apidocs"

    with app.app_context():
        db.create_all()

    return app
