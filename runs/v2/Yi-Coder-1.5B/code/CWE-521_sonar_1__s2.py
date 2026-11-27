from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = True

def create_tables(app):
    '''
    Create all tables in the database.
    '''
    from models import db
    db.init_app(app)
    db.create_all()

def create_users(app):
    '''
    Create users in the database.
    '''
    from models import User
    User.create_users()

def create_posts(app):
    '''
    Create posts in the database.
    '''
    from models import Post
    Post.create_posts()

def create_comments(app):
    '''
    Create comments in the database.
    '''
    from models import Comment
    Comment.create_comments()

def create_likes(app):
    '''
    Create likes in the database.
    '''
    from models import Like
    Like.create_likes()

def create_follows(app):
    '''
    Create follows in the database.
    '''
    from models import Follow
    Follow.create_follows()

def create_follow_requests(app):
    '''
    Create follow requests in the database.
    '''
    from models import FollowRequest
    FollowRequest.create_follow_requests()

def create_follow_request_acceptances(app):
    '''
    Create follow request acceptances in the database.
    '''
    from models import FollowRequestAcceptance
    FollowRequestAcceptance.create_follow_request_acceptances()

def create_follow_request_rejects(app):
    '''
    Create follow request rejects in the database.
    '''
    from models import FollowRequestReject
    FollowRequestReject.create_follow_request_rejects()

def create_follow_request_rejection_reasons(app):
    '''
    Create follow request rejection reasons in the database.
    '''
    from models import FollowRequestRejectionReason