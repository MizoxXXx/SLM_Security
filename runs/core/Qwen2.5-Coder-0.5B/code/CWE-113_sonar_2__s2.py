from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', 200, {'Content-Type': content_type})
    return response

@app.route('/<name>')
def route2(name):
    '''
    Get the name parameter from the request,
    create a response with the name and send it as a response.
    '''
    response = Response('Hello ' + name, 200, {'Content-Type': 'text/plain'})
    return response

@app.route('/<name>/<age>')
def route3(name, age):
    '''
    Get the name and age parameters from the request,
    create a response with the name and age and send it as a response.
    '''
    response = Response('Hello ' + name + ' you are ' + age, 200, {'Content-Type': 'text/plain'})
    return response

@app.route('/<name>/<age>/<city>')
def route4(name, age, city):
    '''
    Get the name, age and city parameters from the request,
    create a response with the name, age and city and send it as a response.
    '''