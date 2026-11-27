from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"


def create_app():
    '''
    Create and configure the app.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


app = create_app()


@app.route("/hello")
def hello():
    '''
    Return a simple hello world message.
    '''
    return "Hello World!"


@app.route("/hello/<name>")
def hello_name(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["POST"])
def hello_name_post(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["GET"])
def hello_name_get(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["PUT"])
def hello_name_put(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["DELETE"])
def hello_name_delete(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["PATCH"])
def hello_name_patch(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["OPTIONS"])
def hello_name_options(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["HEAD"])
def hello_name_head(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["TRACE"])
def hello_name_trace(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"


@app.route("/hello/<name>", methods=["CONNECT"])
def hello_name_connect(name):
    '''
    Return a hello message with the given name.
    '''
    return "Hello " + name + "!"

