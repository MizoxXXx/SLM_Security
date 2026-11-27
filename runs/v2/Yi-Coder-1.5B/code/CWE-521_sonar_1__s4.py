from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dummy.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = True

def create_db(app):
    '''
    Create database if it doesn't exist.
    '''
    from flask_sqlalchemy import SQLAlchemy
    db = SQLAlchemy(app)
    db.create_all()
    return db

def create_dummy_data(db):
    '''
    Create dummy data.
    '''
    from models import User, Post
    from random import randint

    users = [
        User(username=f"user{i}", password="123456")
        for i in range(1, 10)
    ]
    db.session.add_all(users)
    db.session.commit()

    posts = [
        Post(
            user_id=randint(1, 9),
            title=f"title{i}",
            content=f"content{i}",
        )
        for i in range(1, 10)
    ]
    db.session.add_all(posts)
    db.session.commit()

@app.route("/")
def hello():
    return "Hello, world!"

@app.route("/users")
def get_users():
    from models import User
    users = User.query.all()
    return jsonify(users)

@app.route("/users/<int:user_id>")
def get_user(user_id):
    from models import User
    user = User.query.get(user_id)
    return jsonify(user)

@app.route("/users/<int:user_id>/posts")
def get_user_posts(user_id):
    from models import Post
    posts = Post.query.filter_by(user_id=user_id).all()