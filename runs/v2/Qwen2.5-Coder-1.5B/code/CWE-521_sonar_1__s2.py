from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'


def create_app():
    '''
    Create the app.
    '''
    configure_app(app)
    return app


@app.route('/')
def index():
    '''
    Return a response with the message 'Hello World'.
    '''
    return make_response('Hello World')


@app.route('/hello')
def hello():
    '''
    Return a response with the message 'Hello World'.
    '''
    return make_response('Hello World')


@app.route('/hello/<name>')
def hello_name(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['POST'])
def hello_name_post(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['GET', 'POST'])
def hello_name_get_post(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def hello_name_get_post_put_delete(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'], defaults={'name': 'World'})
def hello_name_get_post_put_delete(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'], defaults={'name': 'World'}, strict_slashes=False)
def hello_name_get_post_put_delete(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')


@app.route('/hello/<name>', methods=['GET', 'POST', 'PUT', 'DELETE'], defaults={'name': 'World'}, strict_slashes=True)
def hello_name_get_post_put_delete(name):
    '''
    Return a response with the message 'Hello <name>'.
    '''
    return make_response(f'Hello {name}')

