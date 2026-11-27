from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


@app.route('/test', methods=['GET'])
def test():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/post', methods=['POST'])
def test_post():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/put', methods=['PUT'])
def test_put():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/delete', methods=['DELETE'])
def test_delete():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/patch', methods=['PATCH'])
def test_patch():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/options', methods=['OPTIONS'])
def test_options():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/head', methods=['HEAD'])
def test_head():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/trace', methods=['TRACE'])
def test_trace():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/connect', methods=['CONNECT'])
def test_connect():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/custom', methods=['CUSTOM'])
def test_custom():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/custom2', methods=['CUSTOM2'])
def test_custom2():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/custom3', methods=['CUSTOM3'])
def test_custom3():
    '''
    Test endpoint.
    '''
    return 'Hello World!'


@app.route('/test/custom4', methods=['CUSTOM4'])
def test_custom4():
    '''
    Test endpoint.
    '''
    return 'Hello World!'

