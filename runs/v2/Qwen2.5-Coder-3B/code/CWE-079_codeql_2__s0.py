from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    # Get the name from the request
    name = request.args.get('name')
    # Validate the name
    if not name:
        return make_response('No name provided', 400)
    # Make a response with the name
    response = make_response(f'Hello, {name}!', 200)
    # Return the response object
    return response

if __name__ == '__main__':
    app.run(debug=True)