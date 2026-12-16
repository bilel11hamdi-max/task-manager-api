from flask import Flask
from .database import init_db, close_db


def create_app(test_config=None):
    """Crée et configure l'application Flask."""
    app = Flask(__name__)

    if test_config:
        app.config.update(test_config)

    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()

    from . import routes
    app.register_blueprint(routes.bp)

    return app