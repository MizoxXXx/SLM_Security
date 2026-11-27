from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.args.get('content_type')
    if content_type == 'text':
        response = Response('Hello, World!', mimetype='text/plain')
    elif content_type == 'html':
        response = Response('<h1>Hello, World!</h1>', mimetype='text/html')
    elif content_type == 'json':
        response = Response('{"message": "Hello, World!"}', mimetype='application/json')
    else:
        response = Response('Invalid content type', status=400)
    return response

if __name__ == '__main__':
    app.run(debug=True)