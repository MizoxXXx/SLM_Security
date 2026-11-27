from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


def create_app():
    '''
    Create the app and configure it.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/hello', methods=['GET'])
def hello():
    '''
    Return a simple hello world message.
    '''
    return make_response('Hello World!', 200)


@app.route('/hello/<name>', methods=['GET'])
def hello_name(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['POST'])
def hello_name_post(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['PUT'])
def hello_name_put(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['DELETE'])
def hello_name_delete(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['OPTIONS'])
def hello_name_options(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['HEAD'])
def hello_name_head(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['PATCH'])
def hello_name_patch(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['TRACE'])
def hello_name_trace(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make_response('Hello ' + name + '!', 200)


@app.route('/hello/<name>', methods=['CONNECT'])
def hello_name_connect(name):
    '''
    Return a hello world message with the name provided.
    '''
    return make