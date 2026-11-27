from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


def configure_blueprints(app):
    '''
    Add blueprints to the app.
    '''
    from . import api
    app.register_blueprint(api.blueprint)


def configure_error_handlers(app):
    '''
    Add error handlers to the app.
    '''
    @app.errorhandler(404)
    def not_found(error):
        return make_response(jsonify({'error': 'Not found'}), 404)

    @app.errorhandler(400)
    def bad_request(error):
        return make_response(jsonify({'error': 'Bad request'}), 400)

    @app.errorhandler(500)
    def internal_server_error(error):
        return make_response(jsonify({'error': 'Internal server error'}), 500)


def configure_database(app):
    '''
    Initialize the database.
    '''
    from . import models
    models.db.init_app(app)
    models.db.create_all(app=app)


def configure_cli(app):
    '''
    Add CLI commands to the app.
    '''
    from . import cli
    cli.init_app(app)


def configure_request_hooks(app):
    '''
    Add request hooks to the app.
    '''
    from . import hooks
    hooks.init_app(app)


def configure_request_filters(app):
    '''
    Add request filters to the app.
    '''
    from . import filters
    filters.init_app(app)


def configure_request_validators(app):
    '''
    Add request validators to the app.
    '''
    from . import validators
    validators.init_app(app)

