from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    # Get the "name" parameter from the request
    name = request.args.get('name')

    # Validate the "name" parameter
    if name is None:
        # If the "name" parameter is not provided, return an error response
        return make_response('Error: "name" parameter is missing', 400)
    elif not name.isalpha():
        # If the "name" parameter contains non-alphabetic characters, return an error response
        return make_response('Error: "name" parameter contains non-alphabetic characters', 400)

    # If the "name" parameter is valid, return a response with the name
    response = make_response(f'Hello, {name}!', 200)
    return response

if __name__ == '__main__':
    app.run(debug=True)