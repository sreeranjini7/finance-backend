from src.routes.dashboard_routes import dashboard_bp
from src.routes.record_routes import record_bp
from src.routes.user_routes import user_bp


def register_routes(app):
    app.register_blueprint(user_bp)
    app.register_blueprint(record_bp)
    app.register_blueprint(dashboard_bp)
