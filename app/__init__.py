from flask import Flask
from flask_sqlalchemy import SQLAlchemy


def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)

    from .routes import main
    app.register_blueprint(main)

    # create tables if they don't exist
    with app.app_context():
        db.create_all()

    return app

db = SQLAlchemy()