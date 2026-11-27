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
    from . import api
    app.register_blueprint(api.api)


def configure_database(app):
    '''
    Create the database tables.
    '''
    from . import models
    models.db.init_app(app)
    models.db.create_all(app=app)


def configure_error_handlers(app):
    '''
    Configure error handlers.
    '''