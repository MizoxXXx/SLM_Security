from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"


def configure_extensions(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask_sqlalchemy import SQLAlchemy
    db = SQLAlchemy(app)
    from models import User
    db.create_all()
    return db


def configure_blueprints(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from views import user_blueprint
    app.register_blueprint(user_blueprint)


def configure_error_handlers(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask import jsonify
    @app.errorhandler(404)
    def not_found(error):
        return make_response(jsonify({'error': 'Not found'}), 404)


def configure_commands(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask_script import Manager
    manager = Manager(app)
    from flask_migrate import Migrate, MigrateCommand
    migrate = Migrate(app, db)
    manager.add_command('db', MigrateCommand)
    return manager


def configure_filters(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask import g, current_app
    @app.before_request
    def before_request():
        g.db = current_app.db
        g.user = current_app.user


def configure_routes(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from views import user_blueprint
    app.register_blueprint(user_blueprint)


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"


def configure_extensions(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask_sqlalchemy import SQLAlchemy
    db = SQLAlchemy(app)
    from models import User
    db.create_all()
    return db


def configure_blueprints(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from views import user_blueprint
    app.register_blueprint(user_blueprint)


def configure_error_handlers(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    from flask import jsonify