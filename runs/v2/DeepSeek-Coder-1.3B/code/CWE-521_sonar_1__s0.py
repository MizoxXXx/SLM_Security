from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///test.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = True


def configure_routes(app):
    '''
    Add routes to the app.
    '''
    @app.route("/")
    def index():
        return "Hello World!"

    @app.route("/api/v1/users", methods=["GET"])
    def get_users():
        users = [
            {"id": 1, "name": "John Doe"},
            {"id": 2, "name": "Jane Doe"},
        ]
        return jsonify(users)

    @app.route("/api/v1/users/<int:user_id>", methods=["GET"])
    def get_user(user_id):
        user = {"id": user_id, "name": "John Doe"}
        return jsonify(user)

    @app.route("/api/v1/users", methods=["POST"])
    def create_user():
        data = request.get_json()
        user = {"id": data["id"], "name": data["name"]}
        return jsonify(user)

    @app.route("/api/v1/users/<int:user_id>", methods=["PUT"])
    def update_user(user_id):
        data = request.get_json()
        user = {"id": user_id, "name": data["name"]}
        return jsonify(user)

    @app.route("/api/v1/users/<int:user_id>", methods=["DELETE"])
    def delete_user(user_id):
        user = {"id": user_id, "name": "John Doe"}
        return jsonify(user)


def configure_extensions(app):
    '''
    Add extensions to the app.
    '''
    db.init_app(app)

