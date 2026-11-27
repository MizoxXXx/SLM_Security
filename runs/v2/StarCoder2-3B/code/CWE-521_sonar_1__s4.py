from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://'


def create_app():
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/ping', methods=['GET'])
def ping():
    return make_response('pong')


@app.route('/echo', methods=['GET'])
def echo():
    return make_response(request.args.get('message'))


@app.route('/echo-json', methods=['GET'])
def echo_json():
    return make_response(request.get_json())


@app.route('/echo-json-post', methods=['POST'])
def echo_json_post():
    return make_response(request.get_json())


@app.route('/echo-json-post-with-data', methods=['POST'])
def echo_json_post_with_data():
    return make_response(request.get_json())


@app.route('/echo-json-post-with-data-and-headers', methods=['POST'])
def echo_json_post_with_data_and_headers():
    return make_response(request.get_json())


@app.route('/echo-json-post-with-data-and-headers-and-cookies', methods=['POST'])
def echo_json_post_with_data_and_headers_and_cookies():
    return make_response(request.get_json())


@app.route('/echo-json-post-with-data-and-headers-and-cookies-and-files', methods=['POST'])
def echo_json_post_with_data_and_headers_and_cookies_and_files():
    return make_response(request.get_json())


@app.route('/echo-json-post-with-data-and-headers-and-cookies-and-files-and-query', methods=['POST'])
def echo_json_post_with_data_and_headers_and_cookies_and_files_and_query():
    return make_response(request.get_json())

