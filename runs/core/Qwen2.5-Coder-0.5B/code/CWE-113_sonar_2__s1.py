from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    if content_type == 'text/html':
        return '<h1>Hello World!</h1>'
    elif content_type == 'application/json':
        return {'message': 'Hello World!'}
    else:
        return Response('Unsupported Content-Type', 406, {'Content-Type': 'text/plain'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)