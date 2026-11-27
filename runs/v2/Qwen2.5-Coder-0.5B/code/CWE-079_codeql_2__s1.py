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
    return make_response(name, 200)

@app.route('/showAge')
def age():
    '''
    Get "age" from the request, validate it,
    make a response with it, and return the response object
    '''
    age = request.args.get('age')
    if not age:
        return make_response('No age provided', 400)
    return make_response(age, 200)

@app.route('/showNameAndAge')
def nameAndAge():
    '''
    Get "name" and "age" from the request, validate them,
    make a response with them, and return the response object
    '''
    name = request.args.get('name')
    age = request.args.get('age')
    if not name or not age:
        return make_response('No name or age provided', 400)
    return make_response(f'{name} is {age} years old', 200)

if __name__ == '__main__':
    app.run(debug=True)