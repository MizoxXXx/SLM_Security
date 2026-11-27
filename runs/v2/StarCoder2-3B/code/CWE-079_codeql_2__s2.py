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
    elif len(name) < 3:
        return make_response('Name is too short', 400)
    else:
        return make_response('Hello, ' + name, 200)

if __name__ == '__main__':
    app.run(debug=True)