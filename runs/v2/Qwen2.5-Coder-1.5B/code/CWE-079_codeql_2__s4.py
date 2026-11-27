from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName2')
def name2():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName3')
def name3():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName4')
def name4():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName5')
def name5():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName6')
def name6():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if not name:
        return make_response('No name provided', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName7')
def name7():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')