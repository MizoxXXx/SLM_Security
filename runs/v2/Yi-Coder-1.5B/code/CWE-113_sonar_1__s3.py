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

@app.route('/cookies')
def cookies():
    '''
    Get the cookies from the request,
    create a response with the cookies and send it as a response.
    '''
    cookies = Headers(request.cookies)
    return Response('', headers=cookies)

@app.route('/form')
def form():
    '''
    Get the form data from the request,
    create a response with the form data and send it as a response.
    '''
    form_data = request.form
    return Response('', data=form_data)

@app.route('/json')
def json():
    '''
    Get the json data from the request,
    create a response with the json data and send it as a response.
    '''
    json_data = request.json
    return Response('', data=json_data)

@app.route('/args')
def args():
    '''
    Get the args from the request,
    create a response with the args and send it as a response.
    '''
    args = request.args
    return Response('', data=args)

@app.route('/files')
def files():
    '''
    Get the files from the request,
    create a response with the files and send it as a response.
    '''
    files = request.files
    return Response('', data=files)

@app.route('/url_encoded')
def url_encoded():
    '''
    Get the url encoded data from the request,
    create a response with the url encoded data and send it as a response.
    '''
    url_encoded_data = request.url_encoded
    return