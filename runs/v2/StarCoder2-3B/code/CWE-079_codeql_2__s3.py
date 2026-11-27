from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/showName')
def name():
    '''
    Get "name" from the request, validate it,
    make a response with it, and return the response object
    '''
    name = request.args.get('name')
    if name:
        return make_response(f'Hello {name}!')
    else:
        return make_response('Hello World!')

if __name__ == '__main__':
    app.run(debug=True)