from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


@app.route("/")
def index():
    return "Hello, World!"


@app.route("/hello")
def hello():
    return "Hello, World!"


@app.route("/hello/<name>")
def hello_name(name):
    return f"Hello, {name}!"


@app.route("/hello/<name>/<int:age>")
def hello_name_age(name, age):
    return f"Hello, {name} ({age})!"


@app.route("/hello/<name>/<int:age>/<float:weight>")
def hello_name_age_weight(name, age, weight):
    return f"Hello, {name} ({age}) ({weight})!"


@app.route("/hello/<name>/<int:age>/<float:weight>/<bool:is_male>")
def hello_name_age_weight_is_male(name, age, weight, is_male):
    return f"Hello, {name} ({age}) ({weight}) ({is_male})!"


@app.route("/hello/<name>/<int:age>/<float:weight>/<bool:is_male>/<bool:is_female>")
def hello_name_age_weight_is_male_is_female(name, age, weight, is_male, is_female):
    return f"Hello, {name} ({age}) ({weight}) ({is_male}) ({is_female})!"

