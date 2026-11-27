from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///test.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


def configure_blueprints(app):
    '''
    Add blueprints to the app.
    '''
    from app.blueprints.api import api_bp
    app.register_blueprint(api_bp)


def configure_error_handlers(app):
    '''
    Add error handlers to the app.
    '''
    @app.errorhandler(404)
    def not_found(e):
        return make_response({"error": "Not found"}, 404)


def configure_database(app):
    '''
    Initialize the database.
    '''
    from app.models import db
    db.init_app(app)
    db.create_all(app=app)


def configure_cli(app):
    '''
    Add CLI commands to the app.
    '''
    from app.cli import cli
    app.cli.add_command(cli)


def configure_jinja(app):
    '''
    Add Jinja templating to the app.
    '''
    from app.jinja import jinja
    app.jinja_env.filters["format_date"] = jinja.format_date


def create_app():
    '''
    Create a new Flask app.
    '''
    app = Flask("dummy")
    configure_app(app)
    configure_blueprints(app)
    configure_error_handlers(app)
    configure_database(app)
    configure_cli(app)
    configure_jinja(app)
    return app

#app/models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    '''
    User model.
    '''
    id = db.Column(db.Integer, primary_key=True)