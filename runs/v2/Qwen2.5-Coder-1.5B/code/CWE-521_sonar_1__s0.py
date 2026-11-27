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
    Return the index page.
    '''
    return make_response('Hello World!')


@app.route('/hello')
def hello():
    '''
    Return the hello page.
    '''
    return make_response('Hello, World!')


@app.route('/hello/<name>')
def hello_name(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['POST'])
def hello_name_post(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST'])
def hello_name_get_post(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return the hello page with the name.
    '''
    return make_response('Hello, {}!'.format(name))

