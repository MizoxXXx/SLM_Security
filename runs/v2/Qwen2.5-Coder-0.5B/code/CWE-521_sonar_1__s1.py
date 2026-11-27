from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'


def create_app():
    '''
    Create a Flask app instance.
    '''
    configure_app(app)
    return app


def create_app_with_db(app):
    '''
    Create a Flask app instance with database link.
    '''
    configure_app(app)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    return app


def create_app_with_db_and_template(app):
    '''
    Create a Flask app instance with database link and template.
    '''
    configure_app(app)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    return app


def create_app_with_db_and_template_and_template(app):
    '''
    Create a Flask app instance with database link, template and template.
    '''
    configure_app(app)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    return app


def create_app_with_db_and_template_and_template_and_template(app):
    '''
    Create a Flask app instance with database link, template, template and template.
    '''
    configure_app(app)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    return app


def create_app_with_db_and_template_and_template_and_template_and_template(app):
    '''
    Create a Flask app instance with database link, template, template, template and template.
    '''
    configure_app(app)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    return app


def create_app_with_db_and_template_and_template_and_template_and_template_and_template(app):
    '''
    Create a Flask app instance with database link, template, template, template, template and template.
    '''
    configure_app(app)