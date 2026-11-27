from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    if content_type is None:
        return Response('No content_type parameter provided.', status=400)
    return Response('Content-Type: {}'.format(content_type), mimetype='text/plain')
