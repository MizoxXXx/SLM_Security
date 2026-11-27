from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'
    app.config['JWT_SECRET_KEY'] = 'secret'
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600
    app.config['JWT_REFRESH_TOKEN_EXPIRES'] = 86400
    app.config['JWT_BLACKLIST_ENABLED'] = True
    app.config['JWT_BLACKLIST_TOKEN_CHECKS'] = ['access', 'refresh']


def configure_blueprints(app):
    '''
    Register blueprints to the app.
    '''
    from .auth import auth_bp
    from .user import user_bp
    from .post import post_bp
    from .comment import comment_bp
    from .like import like_bp
    from .follow import follow_bp
    from .notification import notification_bp
    from .search import search_bp
    from .message import message_bp
    from .report import report_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp
    from .block import block_bp