import base64
from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/execute")
def code_execution():
    '''
    Get "first_name" from the post request object, and decode the string using base64.
    Then, call the setname function with the decoded first_name as argument.
    '''
    first_name = request.args.get('first_name')
    decoded_first_name = base64.b64decode(first_name)
    setname(decoded_first_name)
    return "Hello, " + first_name

@app.route("/setname")
def setname(first_name):
    '''
    Set the name variable to the first_name argument.
    '''
    name = first_name
    return "Hello, " + name

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)