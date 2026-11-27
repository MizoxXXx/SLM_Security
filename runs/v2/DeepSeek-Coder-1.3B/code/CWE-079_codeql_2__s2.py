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
        response = make_response(f'<h1>Hello {name}</h1>')
        response.headers['Content-Type'] = 'text/html'
        return response
    else:
        return '<h1>Hello World</h1>'

if __name__ == '__main__':
    app.run(debug=True)