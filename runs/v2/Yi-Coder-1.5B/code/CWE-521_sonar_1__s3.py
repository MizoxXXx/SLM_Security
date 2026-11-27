from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ECHO'] = True
    app.config['SQLALCHEMY_POOL_SIZE'] = 10
    app.config['SQLALCHEMY_POOL_TIMEOUT'] = 10
    app.config['SQLALCHEMY_MAX_OVERFLOW'] = 10
    app.config['SQLALCHEMY_POOL_RECYCLE'] = 20

    # configure SQLAlchemy
    from flask_sqlalchemy import SQLAlchemy
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ECHO'] = True
    app.config['SQLALCHEMY_POOL_SIZE'] = 10
    app.config['SQLALCHEMY_POOL_TIMEOUT'] = 10
    app.config['SQLALCHEMY_MAX_OVERFLOW'] = 10
    app.config['SQLALCHEMY_POOL_RECYCLE'] = 20
    db = SQLAlchemy(app)

    # configure Flask-RESTful
    from flask_restful import Api
    api = Api(app)

    # configure Flask-RESTful-SQLAlchemy
    from flask_restful_sqlalchemy import Resource, jsonify_serializer
    from flask_restful_sqlalchemy_kwargs import Resource as ResourceKwargs

    # configure Flask-RESTful-SQLAlchemy-JSON
    from flask_restful_json import jsonify_serializer

    # configure Flask-RESTful-SQLAlchemy-JSON-Pagination
    from flask_restful_json_pagination import jsonify_serializer

    # configure Flask-RESTful-SQLAlchemy-JSON-P