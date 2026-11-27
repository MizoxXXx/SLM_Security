import base64
from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/execute")
def code_execution():
    '''
    Get "first_name" from the post request object, and decode the string using base64.
    Then, call the setname function with the decoded first_name as argument.
    '''
    first_name = request.form.get("first_name")
    decoded_name = base64.b64decode(first_name).decode("utf-8")
    setname(decoded_name)
    return "Name set to " + decoded_name

@app.route("/getname")
def get_name():
    '''
    Get the name from the setname function and return it as a response.
    '''
    name = getname()
    return name

def setname(name):
    '''
    Set the name in the global variable "name" and return the name.
    '''
    global name
    name = name
    return name

def getname():
    '''
    Return the name from the global variable "name".
    '''
    return name

if __name__ == "__main__":
    app.run()