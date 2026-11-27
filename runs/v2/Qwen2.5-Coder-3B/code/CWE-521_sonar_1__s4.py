from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"


def create_app():
    '''
    Create a Flask app with the dummy blueprint.
    '''
    configure_app(app)
    app.register_blueprint(dummy)
    return app


@app.route("/")
def index():
    '''
    Return a simple string.
    '''
    return "Hello, World!"


@app.route("/hello")
def hello():
    '''
    Return a simple string.
    '''
    return "Hello, World!"


@app.route("/hello/<name>")
def hello_name(name):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world")
def hello_name_world(name):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>")
def hello_name_world_age(name, age):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>/")
def hello_name_world_age_slash(name, age):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>/hello")
def hello_name_world_age_hello(name, age):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>/hello/")
def hello_name_world_age_hello_slash(name, age):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>/hello/<int:count>")
def hello_name_world_age_hello_count(name, age, count):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"


@app.route("/hello/<name>/world/<int:age>/hello/<int:count>/")
def hello_name_world_age_hello_count_slash(name, age, count):
    '''
    Return a simple string.
    '''
    return "Hello, " + name + "!"

