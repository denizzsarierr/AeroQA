from flask import Flask
from app.config import Config


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config is not None:
        app.config.update(test_config)

    from app import database
    database.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    return app
