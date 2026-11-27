from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ECHO'] = True
    app.config['SECRET_KEY'] = 'secret'


def configure_blueprints(app):
    '''
    Register all blueprints to the app.
    '''
    from . import api
    app.register_blueprint(api.api)


def configure_error_handlers(app):
    '''
    Register error handlers to the app.
    '''
    @app.errorhandler(404)
    def page_not_found(e):
        return make_response('404: Page not found.', 404)

    @app.errorhandler(405)
    def method_not_allowed(e):
        return make_response('405: Method not allowed.', 405)


def configure_logging(app):
    '''
    Configure logging.
    '''
    import logging
    from logging.handlers import RotatingFileHandler
    file_handler = RotatingFileHandler('logs/dummy.log', maxBytes=10240, backupCount=10)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'))
    app.logger.addHandler(file_handler)


def configure_extensions(app):
    '''
    Configure extensions.
    '''
    from . import db
    db.init_app(app)


def configure_context_processors(app):
    '''
    Configure context processors.
    '''
    @app.context_processor
    def inject_user():
        return dict(user='dummy')


def configure_before_request_handlers(app):
    '''
    Configure before request handlers.
    '''
    @app.before_request
    def before_request():
        app.logger.info('before_request')


def configure_after_request_handlers(app):
    '''
    Configure after request handlers.
    '''
    @app.after_request
    def after_request(response):
        app.logger.info('after_request')
        return response


def configure_teardown_request_handlers(app):
    '''
    Configure teardown request handlers.
    '''
    @app.teardown_request
    def teardown_request(exception):
        app.logger.info('teardown_request')


def configure_cli_commands(app):
    '''
    Configure CLI commands.
    '''
    from . import cli
    cli.init_app(app)


def configure_all(app):
    '''
    Configure all.
    '''
    configure_app(app)
    configure_blueprints(app)
    configure_error_handlers(app)
    configure_logging(app)
    configure_extensions