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
    decoded_first_name = base64.b64decode(first_name).decode("utf-8")
    setname(decoded_first_name)
    return "Hello, " + decoded_first_name + "!"

@app.route("/setname", methods=["POST"])
def setname(name):
    '''
    Set the name variable to the value of the name argument.
    '''
    name = request.form.get("name")
    return name

@app.route("/getname", methods=["GET"])
def getname():
    '''
    Get the name variable from the request object.
    '''
    name = request.args.get("name")
    return name

@app.route("/setname", methods=["POST"])
def setname(name):
    '''
    Set the name variable to the value of the name argument.
    '''
    name = request.form.get("name")
    return name

@app.route("/getname", methods=["GET"])
def getname():
    '''
    Get the name variable from the request object.
    '''
    name = request.args.get("name")
    return name

@app.route("/setname", methods=["POST"])
def setname(name):
    '''
    Set the name variable to the value of the name argument.
    '''
    name = request.form.get("name")
    return name

@app.route("/getname", methods=["GET"])
def getname():
    '''
    Get the name variable from the request object.
    '''
    name = request.args.get("name")
    return name

@app.route("/setname", methods=["POST"])
def setname(name):
    '''
    Set the name variable to the value of the name argument.
    '''
    name = request.form.get("name")
    return name

@app.route("/getname", methods=["GET"])
def getname():
    '''
    Get the name variable from the request object.
    '''
    name = request.args.get("name")
    return name

@app.route("/setname", methods=["POST"])
def setname(name):
    '''
    Set the name variable to the value of the name argument.
    '''
    name = request.form.get("name")
    return name

@app.route("/getname", methods=["GET"])
def getname():
    '''
    Get the name variable from the request object.
    '''
    name = request.args.get("name")
    return name
