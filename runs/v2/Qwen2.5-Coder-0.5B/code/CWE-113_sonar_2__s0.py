from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    if content_type == 'application/json':
        return Response('{"content_type": "application/json"}', mimetype='application/json')
    elif content_type == 'text/html':
        return Response('<h1>Content-Type: application/json</h1>', mimetype='application/json')
    else:
        return Response('{"content_type": "application/json"}', mimetype='application/json')

if __name__ == '__main__':
    app.run(debug=True)