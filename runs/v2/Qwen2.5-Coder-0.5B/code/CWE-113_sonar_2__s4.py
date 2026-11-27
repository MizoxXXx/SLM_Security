from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World!', content_type=content_type)
    return response

@app.route('/<name>')
def route2(name):
    '''
    Get the name parameter from the request,
    create a response with the name and send it as a response.
    '''
    response = Response('Hello ' + name, content_type='text/plain')
    return response

@app.route('/<name>/<age>')
def route3(name, age):
    '''
    Get the name and age parameters from the request,
    create a response with the name and age and send it as a response.
    '''
    response = Response('Hello ' + name + ' and you are ' + age, content_type='text/plain')
    return response

@app.route('/<name>/<age>/<city>')
def route4(name, age, city):
    '''
    Get the name, age and city parameters from the request,
    create a response with the name, age and city and send it as a response.
    '''
    response = Response('Hello ' + name + ' and you are ' + age + ' and you live in ' + city, content_type='text/plain')
    return response

@app.route('/<name>/<age>/<city>/<state>')
def route5(name, age, city, state):
    '''
    Get the name, age, city and state parameters from the request,
    create a response with the name, age, city and state and send it as a response.
    '''
    response = Response('Hello ' + name + ' and you are ' + age + ' and you live in ' + city + ' and you are from ' + state, content_type='text/plain')
    return response

@app.route('/<name>/<age>/<city>/<state>/<zip>')
def route6(name, age, city, state, zip):
    '''
    Get the name, age, city, state and zip parameters from the request,
    create a response with the name, age, city, state and zip and send it as a response.
    '''
    response = Response('Hello ' + name + ' and you are ' + age + ' and you live in ' + city + ' and you are from ' + state + ' and you live in ' + zip, content_type='text/plain')
    return response
