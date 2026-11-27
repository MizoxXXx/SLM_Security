from flask import Response, request, Flask
from werkzeug.datastructures import Headers

app = Flask(__name__)


@app.route('/route')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['POST'])
def post():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['GET'])
def get():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['PUT'])
def put():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response

