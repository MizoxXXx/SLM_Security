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
    return Response(content_type=content_type)


@app.route('/headers')
def headers():
    '''
    Get the headers from the request,
    create a response with the headers and send it as a response.
    '''
    headers = request.headers
    return Response(headers=headers)


@app.route('/headers-as-dict')
def headers_as_dict():
    '''
    Get the headers from the request,
    create a response with the headers as a dict and send it as a response.
    '''
    headers = request.headers
    return Response(headers=dict(headers))


@app.route('/headers-as-list')
def headers_as_list():
    '''
    Get the headers from the request,
    create a response with the headers as a list and send it as a response.
    '''
    headers = request.headers
    return Response(headers=list(headers))


@app.route('/headers-as-list-of-tuples')
def headers_as_list_of_tuples():
    '''
    Get the headers from the request,
    create a response with the headers as a list of tuples and send it as a response.
    '''
    headers = request.headers
    return Response(headers=list(headers.items()))


@app.route('/headers-as-list-of-tuples-with-name-value')
def headers_as_list_of_tuples_with_name_value():
    '''
    Get the headers from the request,
    create a response with the headers as a list of tuples with name and value and send it as a response.
    '''
    headers = request.headers
    return Response(headers=[(name, value) for name, value in headers.items()])


@app.route('/headers-as-list-of-tuples-with-name-value-and-type')
def headers_as_list_of_tuples_with_name_value_and_type():
    '''
    Get the headers from the request,
    create a response with the headers as a list of tuples with name, value and type and send it as a response.
    '''
    headers = request.headers
    return Response(headers=[(name, value, type(value)) for name, value in headers.items()])

