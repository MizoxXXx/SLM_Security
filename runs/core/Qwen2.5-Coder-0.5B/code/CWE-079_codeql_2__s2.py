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
        return make_response('name is required', 400)
    return make_response(name, 200)

@app.route('/showAge')
def age():
    '''
    Get "age" from the request, validate it,
    make a response with it, and return the response object
    '''
    age = request.args.get('age')
    if not age:
        return make_response('age is required', 400)
    return make_response(age, 200)

@app.route('/showAddress')
def address():
    '''
    Get "address" from the request, validate it,
    make a response with it, and return the response object
    '''
    address = request.args.get('address')
    if not address:
        return make_response('address is required', 400)
    return make_response(address, 200)

@app.route('/showPhone')
def phone():
    '''
    Get "phone" from the request, validate it,
    make a response with it, and return the response object
    '''
    phone = request.args.get('phone')