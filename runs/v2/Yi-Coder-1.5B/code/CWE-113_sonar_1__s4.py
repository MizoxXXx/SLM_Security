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
    return Response(content_type=content_type)

@app.route('/route/<content_type>')
def route_with_content_type(content_type):
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    return Response(content_type=content_type)

@app.route('/route/<content_type>/<content_length>')
def route_with_content_type_and_content_length(content_type, content_length):
    '''
    Get the content_type and content_length parameters from the request,
    create a response with the content_type and content_length and send it as a response.
    '''
    return Response(content_type=content_type, content_length=content_length)

@app.route('/route/<content_type>/<content_length>/<content_length_2>')
def route_with_content_type_and_content_length_and_content_length_2(content_type, content_length, content_length_2):
    '''
    Get the content_type, content_length and content_length_2 parameters from the request,
    create a response with the content_type, content_length and content_length_2 and send it as a response.
    '''
    return Response(content_type=content_type, content_length=content_length, content_length_2=content_length_2)
