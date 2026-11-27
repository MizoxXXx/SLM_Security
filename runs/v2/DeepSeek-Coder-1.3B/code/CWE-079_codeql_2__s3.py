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
        return make_response('Name is required', 400)
    if len(name) < 3:
        return make_response('Name must be at least 3 characters', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName2')
def name2():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name is None:
        return make_response('Name is required', 400)
    if len(name) < 3:
        return make_response('Name must be at least 3 characters', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName3')
def name3():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name is None:
        return make_response('Name is required', 400)
    if len(name) < 3:
        return make_response('Name must be at least 3 characters', 400)
    return make_response(f'Hello {name}', 200)

@app.route('/showName4')
def name4():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name is None:
        return make_response('Name is required', 400)
    if len(name) < 3:
        return make_response('Name must be at least 3 characters', 400)
    return make_response(f'Hello {name}', 200)
