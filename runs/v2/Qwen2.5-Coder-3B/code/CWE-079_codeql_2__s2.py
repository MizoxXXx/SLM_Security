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
    else:
        response = make_response(f'Hello {name}!')
        return response

@app.route('/showName/<name>')
def name2(name):
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    if name is None:
        return make_response('No name provided', 400)
    else:
        response = make_response(f'Hello {name}!')
        return response

if __name__ == '__main__':
    app.run(debug=True)