from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = True

def configure_app_debug(app):
    '''
    Add debug mode to the app.
    '''
    app.debug = True

def configure_app_secret_key(app):
    '''
    Add secret key to the app.
    '''
    app.secret_key = "secret"

def configure_app_session_cookie_name(app):
    '''
    Add session cookie name to the app.
    '''
    app.session_cookie_name = "session"
