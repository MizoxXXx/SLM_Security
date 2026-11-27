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
        return make_response('name is required', 400)
    return make_response(name, 200)

@app.route('/showAge')
def age():
    '''
    Get "age" from the request, validate it,
    make a response with it, and return the response object
    '''
    age = request.args.get('age')
    if age is None:
        return make_response('age is required', 400)
    return make_response(age, 200)

if __name__ == '__main__':
    app.run(debug=True)