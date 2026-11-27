from flask import Response, request, Flask
from werkzeug.datastructures import Headers

app = Flask(__name__)


@app.route('/route')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    response = Response(content_type=content_type)
    return response


@app.route('/headers')
def headers():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    response = Response(content_type=content_type)
    response.headers['X-Custom-Header'] = 'My custom header'
    return response


@app.route('/headers-with-headers')
def headers_with_headers():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    response = Response(content_type=content_type)
    response.headers['X-Custom-Header'] = 'My custom header'
    response.headers['X-Custom-Header-2'] = 'My custom header 2'
    return response


@app.route('/headers-with-headers-and-cookies')
def headers_with_headers_and_cookies():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    response = Response(content_type=content_type)
    response.headers['X-Custom-Header'] = 'My custom header'
    response.headers['X-Custom-Header-2'] = 'My custom header 2'
    response.set_cookie('my_cookie', 'my_cookie_value')
    return response


@app.route('/headers-with-headers-and-cookies-and-headers')
def headers_with_headers_and_cookies_and_headers():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''