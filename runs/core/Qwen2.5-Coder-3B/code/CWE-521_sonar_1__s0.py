from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'


def create_app():
    '''
    Create a Flask app with the given configuration.
    '''
    configure_app(app)
    return app


@app.route("/")
def index():
    '''
    Return a simple HTML page.
    '''
    return "<h1>Hello World!</h1>"


@app.route("/hello")
def hello():
    '''
    Return a simple HTML page.
    '''
    return "<h1>Hello World!</h1>"


@app.route("/hello/<name>")
def hello_name(name):
    '''
    Return a simple HTML page.
    '''
    return "<h1>Hello {}!</h1>".format(name)


@app.route("/hello/<name>/<int:age>")
def hello_name_age(name, age):
    '''
    Return a simple HTML page.
    '''