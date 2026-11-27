from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name is None:
        return make_response('No name provided', 400)
    response = make_response(f'Hello, {name}!')
    return response

@app.route('/showName/<name>')
def name2(name):
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    if name is None:
        return make_response('No name provided', 400)
    response = make_response(f'Hello, {name}!')
    return response

@app.route('/showName/<int:age>')
def age(age):
    '''
    Get "age" from the request, validate it,
    make a response with it, and return the response object
    '''
    if age is None:
        return make_response('No age provided', 400)
    response = make_response(f'Hello, you are {age} years old!')
    return response

@app.route('/showName/<int:age>/<name>')
def age_name(age, name):
    '''
    Get "age" and "name" from the request, validate them,
    make a response with it, and return the response object
    '''
    if age is None or name is None:
        return make_response('No age or name provided', 400)
    response = make_response(f'Hello, {name}! You are {age} years old!')
    return response

@app.route('/showName/<int:age>/<name>/<int:height>')
def age_name_height(age, name, height):
    '''
    Get "age", "name", and "height" from the request, validate them,
    make a response with it, and return the response object
    '''
    if age is None or name is None or height is None:
        return make_response('No age, name, or height provided', 400)
    response = make_response(f'Hello, {name}! You are {age} years old and {height} cm tall!')
    return response

@app.route('/showName/<int:age>/<name>/<int:height>/<int:weight>')
def age_name_height_weight(age, name, height, weight):
    '''
    Get "age", "name", "height", and "weight" from the request, validate them,
    make a response with it, and return the response object
    '''
   