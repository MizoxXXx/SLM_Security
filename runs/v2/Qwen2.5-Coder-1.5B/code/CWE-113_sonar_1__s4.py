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
    response = Response('Hello World!', content_type=content_type)
    return response


@app.route('/headers')
def headers():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    headers = Headers({'Content-Type': content_type})
    response = Response('Hello World!', headers=headers)
    return response


@app.route('/headers2')
def headers2():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    response = Response('Hello World!', content_type=content_type)
    response.headers.add('Content-Type', content_type)
    return response


if __name__ == '__main__':
    app.run(debug=True)