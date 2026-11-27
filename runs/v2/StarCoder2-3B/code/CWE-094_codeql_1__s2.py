import base64
from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/execute")
def code_execution():
    '''
    Get "first_name" from the post request object, and decode the string using base64.
    Then, call the setname function with the decoded first_name as argument.
    '''
    first_name = request.args.get("first_name")
    first_name = base64.b64decode(first_name).decode("utf-8")
    setname(first_name)
    return "Hello, " + first_name + "!"

def setname(name):
    '''
    Set the global variable "name" to the argument "name".
    '''
    global name
    name = name

@app.route("/name")
def get_name():
    '''
    Return the global variable "name" as a response.
    '''
    return name

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)