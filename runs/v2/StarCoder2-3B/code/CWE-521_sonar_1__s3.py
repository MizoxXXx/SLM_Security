from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///test.db"


@app.route("/api/v1/dummy", methods=["POST"])
def dummy():
    '''
    Dummy endpoint to test the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["GET"])
def health():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["POST"])
def health_post():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["PUT"])
def health_put():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["DELETE"])
def health_delete():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["PATCH"])
def health_patch():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["OPTIONS"])
def health_options():
    '''
    Health endpoint to check the health of the application.
    '''
    return make_response(
        {"message": "Hello World!"}, 200
    )


@app.route("/api/v1/dummy/health", methods=["HEAD"])
def health_head():
    '''
    Health endpoint to check the health of the application.
    '''