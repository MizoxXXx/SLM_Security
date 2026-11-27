from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'


def create_app():
    '''
    Create the app and configure it.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/')
def index():
    '''
    Return a response with the content of the index.html file.
    '''
    return make_response(open('index.html').read())


@app.route('/api')
def api():
    '''
    Return a response with the content of the api.html file.
    '''
    return make_response(open('api.html').read())


@app.route('/api/health')
def health():
    '''
    Return a response with the content of the health.html file.
    '''
    return make_response(open('health.html').read())


@app.route('/api/health', methods=['POST'])
def health_post():
    '''
    Return a response with the content of the health.html file.
    '''
    return make