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
        return make_response('Missing name', 400)
    if not name.isalpha():
        return make_response('Name must be alphabetic', 400)
    return make_response(f'Hello, {name}', 200)

if __name__ == '__main__':
    app.run(debug=True)