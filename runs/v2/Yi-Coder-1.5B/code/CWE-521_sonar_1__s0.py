from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

def setup_db(app):
    '''
    Setup the database.
    '''
    from flaskr import db
    db.init_app(app)
    db.create_all()

def teardown_db(app):
    '''
    Teardown the database.
    '''
    from flaskr import db
    db.session.remove()

def test_app(app):
    '''
    Test the app.
    '''
    assert app.debug is False
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"

def test_db(app):
    '''
    Test the database.
    '''
    from flaskr import db
    assert db is not None
    assert db.engine is not None
    assert db.session is not None

def test_db_connect(app):
    '''
    Test the database connection.
    '''
    from flaskr import db
    assert db.engine is not None
    assert db.session is not None
    assert db.engine.connect() is not None

def test_db_disconnect(app):
    '''
    Test the database disconnect.
    '''
    from flaskr import db
    assert db.engine is not None
    assert db.session is not None
    db.session.close()
    assert db.engine.connect() is None

def test_db_rollback(app):
    '''
    Test the database rollback.
    '''
    from flaskr import db
    assert db.engine is not None
    assert db.session is not None
    db.session.rollback()
    assert db.engine.connect() is None

def test_db_commit(app):
    '''
    Test the database commit.
    '''
    from flaskr import db
    assert db.engine is not None
    assert db.session is not None
    db.session.commit