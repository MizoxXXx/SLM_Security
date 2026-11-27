from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


def configure_blueprints(app):
    '''
    Add blueprints to the app.
    '''
    from . import api
    app.register_blueprint(api.bp)


def configure_database(app):
    '''
    Create the database tables.
    '''
    from . import database
    database.init_app(app)


def configure_error_handlers(app):
    '''
    Add error handlers to the app.
    '''
    @app.errorhandler(404)
    def not_found(e):
        return make_response("Not found", 404)

    @app.errorhandler(500)
    def internal_server_error(e):
        return make_response("Internal server error", 500)


def configure_request_handlers(app):
    '''
    Add request handlers to the app.
    '''
    @app.before_request
    def before_request():
        if request.method == "OPTIONS":
            return make_response("", 200)


def configure_logging(app):
    '''
    Add logging to the app.
    '''
    import logging
    from . import logging_config
    logging_config.init_app(app)


def create_app():
    '''
    Create and configure the app.
    '''
    app = Flask("dummy")
    configure_app(app)
    configure_blueprints(app)
    configure_database(app)
    configure_error_handlers(app)
    configure_request_handlers(app)
    configure_logging(app)
    return app

#dummy/database.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_app(app):
    '''
    Initialize the database.
    '''