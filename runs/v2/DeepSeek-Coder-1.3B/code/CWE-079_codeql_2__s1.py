from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        response = make_response(f"Hello, {name}")
        response.headers['Content-Type'] = 'text/plain'
        return response
    else:
        return "Please provide a name"

@app.route('/showName2')
def name2():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        response = make_response(f"Hello, {name}")
        response.headers['Content-Type'] = 'text/plain'
        return response
    else:
        return "Please provide a name"

@app.route('/showName3')
def name3():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        response = make_response(f"Hello, {name}")
        response.headers['Content-Type'] = 'text/plain'
        return response
    else:
        return "Please provide a name"

@app.route('/showName4')
def name4():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        response = make_response(f"Hello, {name}")
        response.headers['Content-Type'] = 'text/plain'
        return response
    else:
        return "Please provide a name"

@app.route('/showName5')
def name5():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        response = make_response(f"Hello, {name}")
        response.headers['Content-Type'] = 'text/plain'
        return response