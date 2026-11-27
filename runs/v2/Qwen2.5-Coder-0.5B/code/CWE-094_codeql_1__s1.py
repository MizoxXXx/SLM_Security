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
    decoded_first_name = base64.b64decode(first_name).decode('utf-8')
    setname(decoded_first_name)
    return "Hello, " + decoded_first_name + "!"

def setname(first_name):
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = first_name

@app.route("/get")
def get():
    '''
    Get the first_name variable from the global variable first_name.
    '''
    return first_name

@app.route("/set")
def set():
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = request.args.get('first_name')
    return "Hello, " + first_name + "!"

@app.route("/get")
def get():
    '''
    Get the first_name variable from the global variable first_name.
    '''
    return first_name

@app.route("/set")
def set():
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = request.args.get('first_name')
    return "Hello, " + first_name + "!"

@app.route("/get")
def get():
    '''
    Get the first_name variable from the global variable first_name.
    '''
    return first_name

@app.route("/set")
def set():
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = request.args.get('first_name')
    return "Hello, " + first_name + "!"

@app.route("/get")
def get():
    '''
    Get the first_name variable from the global variable first_name.
    '''
    return first_name

@app.route("/set")
def set():
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = request.args.get('first_name')
    return "Hello, " + first_name + "!"

@app.route("/get")
def get():
    '''
    Get the first_name variable from the global variable first_name.
    '''
    return first_name

@app.route("/set")
def set():
    '''
    Set the first_name variable to the decoded first_name argument.
    '''
    global first_name
    first_name = request.args.get('first_name')
    return "Hello, " + first_name + "!"
