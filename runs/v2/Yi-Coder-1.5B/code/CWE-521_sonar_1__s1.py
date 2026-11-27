from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

def create_db(app):
    '''
    Create dummy.db database if it doesn't exist.
    '''
    from sqlalchemy.exc import SQLAlchemyError
    from sqlalchemy.orm import Session

    with app.app_context():
        db = app.extensions["sqlalchemy"]
        db.create_all()

def create_dummy_data(app):
    '''
    Create dummy data.
    '''
    from sqlalchemy.exc import SQLAlchemyError
    from sqlalchemy.orm import Session

    with app.app_context():
        db = app.extensions["sqlalchemy"]
        session = Session(db.engine)
        try:
            db.session.add(
                User(
                    username="dummy",
                    password="dummy",
                    email="dummy@dummy.com",
                    is_admin=True,
                )
            )
            db.session.commit()
        except SQLAlchemyError as e:
            print(e)
            db.session.rollback()

@app.route("/")
def hello():
    return "Hello, world!"

@app.route("/api/v1/users", methods=["GET"])
def get_users():
    from sqlalchemy.exc import SQLAlchemyError
    from sqlalchemy.orm import Session

    with app.app_context():
        db = app.extensions["sqlalchemy"]
        session = Session(db.engine)
        try:
            users = session.query(User).all()
            return make_response(jsonify(users), 200)
        except SQLAlchemyError as e:
            print(e)
            return make_response(jsonify({"error": "Database error"}), 500)
