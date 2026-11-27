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


@app.route('/route2')
def route2():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route3')
def route3():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route4')
def route4():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route5')
def route5():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route6')
def route6():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route7')
def route7():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response


@app.route('/route8')
def route8():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', content_type=content_type)
    return response

