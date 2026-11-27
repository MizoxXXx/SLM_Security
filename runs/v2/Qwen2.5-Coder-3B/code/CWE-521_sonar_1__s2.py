from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"


def create_app():
    '''
    Create and configure the Flask app.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route("/")
def index():
    '''
    Return a simple message.
    '''
    return "Hello World!"


@app.route("/hello/<name>")
def hello(name):
    '''
    Return a personalized message.
    '''
    return f"Hello {name}!"


@app.route("/greet", methods=["POST"])
def greet():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["GET"])
def greet_get():
    '''
    Return a personalized message.
    '''
    name = request.args.get("name")
    return f"Hello {name}!"


@app.route("/greet", methods=["PUT"])
def greet_put():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["DELETE"])
def greet_delete():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["PATCH"])
def greet_patch():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["POST"])
def greet_post():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["GET"])
def greet_get():
    '''
    Return a personalized message.
    '''
    name = request.args.get("name")
    return f"Hello {name}!"


@app.route("/greet", methods=["PUT"])
def greet_put():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["DELETE"])
def greet_delete():
    '''
    Return a personalized message.
    '''
    name = request.json["name"]
    return f"Hello {name}!"


@app.route("/greet", methods=["PATCH"])
def greet_patch():
    '''
    Return a personalized message.
    '''