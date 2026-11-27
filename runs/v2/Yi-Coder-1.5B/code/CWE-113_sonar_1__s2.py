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

@app.route('/route/<content_type>/<content_type2>')
def route_with_content_type_and_content_type2(content_type, content_type2):
    '''
    Get the content_type and content_type2 parameters from the request,
    create a response with the content_type and content_type2 and send it as a response.
    '''
    return Response(content_type=content_type, content_type2=content_type2)

@app.route('/route/<content_type>/<content_type2>/<content_type3>')
def route_with_content_type_and_content_type2_and_content_type3(content_type, content_type2, content_type3):
    '''
    Get the content_type, content_type2 and content_type3 parameters from the request,
    create a response with the content_type, content_type2 and content_type3 and send it as a response.
    '''
    return Response(content_type=content_type, content_type2=content_type2, content_type3=content_type3)
