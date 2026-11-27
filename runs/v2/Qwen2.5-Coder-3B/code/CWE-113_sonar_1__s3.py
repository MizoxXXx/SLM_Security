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
    return Response('Hello World!', content_type=content_type)


@app.route('/route2')
def route2():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route3')
def route3():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route4')
def route4():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route5')
def route5():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route6')
def route6():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route7')
def route7():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route8')
def route8():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    return Response('Hello World!', content_type=content_type)


@app.route('/route9')
def route9():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get