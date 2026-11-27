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
def route_post():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['PUT'])
def route_put():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['DELETE'])
def route_delete():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['PATCH'])
def route_patch():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['OPTIONS'])
def route_options():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['HEAD'])
def route_head():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route', methods=['TRACE'])
def route_trace():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')