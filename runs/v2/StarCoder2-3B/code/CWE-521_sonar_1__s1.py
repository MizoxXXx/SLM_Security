from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


def create_app():
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/api/v1/dummy', methods=['GET'])
def dummy():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['POST'])
def dummy_post():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['PUT'])
def dummy_put():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['DELETE'])
def dummy_delete():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['PATCH'])
def dummy_patch():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['OPTIONS'])
def dummy_options():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['HEAD'])
def dummy_head():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['CONNECT'])
def dummy_connect():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['TRACE'])
def dummy_trace():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['SEARCH'])
def dummy_search():
    return make_response(jsonify({'message': 'Hello World'}), 200)


@app.route('/api/v1/dummy', methods=['PURGE'])
def dummy_purge():
    return