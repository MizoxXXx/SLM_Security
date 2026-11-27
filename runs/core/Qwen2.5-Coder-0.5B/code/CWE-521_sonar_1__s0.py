from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'


def create_app():
    '''
    Create an instance of Flask app.
    '''
    configure_app(app)
    return app


def create_database(app):
    '''
    Create a database table if it doesn't exist.
    '''
    from database import Database
    database = Database()
    database.create_table()


def create_app_with_database(app):
    '''
    Create an instance of Flask app with database link.
    '''
    configure_app(app)
    create_database(app)
    return app


def create_app_with_database_and_create_table(app):
    '''
    Create an instance of Flask app with database link and create table.
    '''
    configure_app(app)
    create_database(app)
    create_app_with_database(app)
    return app

