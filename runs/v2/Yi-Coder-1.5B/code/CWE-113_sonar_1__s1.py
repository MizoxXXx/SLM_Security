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
    if content_type is None:
        content_type = 'text/plain'
    return Response('Hello, World!', mimetype=content_type)

@app.route('/headers')
def headers():
    '''
    Get the headers from the request,
    create a response with the headers and send it as a response.
    '''
    headers = Headers(request.headers)
    return Response('', headers=headers)
