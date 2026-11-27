from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


@app.route('/api/v1/test', methods=['GET'])
def test():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['POST'])
def test_post():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['PUT'])
def test_put():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['DELETE'])
def test_delete():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['PATCH'])
def test_patch():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['OPTIONS'])
def test_options():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['HEAD'])
def test_head():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['CONNECT'])
def test_connect():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['TRACE'])
def test_trace():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['SEARCH'])
def test_search():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['PROPFIND'])
def test_propfind():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['PROPPATCH'])
def test_proppatch():
    return make_response('OK', 200)


@app.route('/api/v1/test', methods=['MKCOL'])
def test_mkcol():
    return make_response('OK', 200)