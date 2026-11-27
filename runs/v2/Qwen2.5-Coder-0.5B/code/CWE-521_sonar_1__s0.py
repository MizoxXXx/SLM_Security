from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'


def create_app(config_name):
    '''
    Create a Flask app with the given config name.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    return app


def create_app_with_config(config_name):
    '''
    Create a Flask app with the given config name.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    return app


def create_app_with_config_and_database(config_name, database_url):
    '''
    Create a Flask app with the given config name and database URL.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    return app


def create_app_with_config_and_database_and_secret_key(config_name, database_url, secret_key):
    '''
    Create a Flask app with the given config name, database URL, and secret key.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SECRET_KEY'] = secret_key
    return app


def create_app_with_config_and_database_and_secret_key_and_template(config_name, database_url, secret_key, template):
    '''
    Create a Flask app with the given config name, database URL, secret key, and template.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SECRET_KEY'] = secret_key
    app.config['TEMPLATES_AUTO_RELOAD'] = True
    app.register_blueprint(template)
    return app


def create_app_with_config_and_database_and_secret_key_and_template_and_template(config_name, database_url, secret_key, template, template_name):
    '''
    Create a Flask app with the given config name, database URL, secret key, template, and template name.
    '''
    configure_app(app)
    app.config.from_object(config_name)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SECRET_KEY'] = secret_key
    app.config['TEMPLATES_AUTO_RELOAD'] = True
    app.register_blueprint(template)
    app.register_blueprint(template_name)
    return app

