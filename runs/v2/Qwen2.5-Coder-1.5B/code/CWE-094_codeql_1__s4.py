import base64
from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/execute")
def code_execution():
    '''
    Get "first_name" from the post request object, and decode the string using base64.
    Then, call the setname function with the decoded first_name as argument.
    '''
    first_name = request.form.get('first_name')
    first_name = base64.b64decode(first_name).decode('utf-8')
    setname(first_name)
    return "Hello, " + first_name + "!"

@app.route("/setname")
def setname(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname")
def getname():
    '''
    Get the name variable and return it.
    '''
    return name

@app.route("/setname2")
def setname2(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname2")
def getname2():
    '''
    Get the name variable and return it.
    '''
    return name

@app.route("/setname3")
def setname3(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname3")
def getname3():
    '''
    Get the name variable and return it.
    '''
    return name

@app.route("/setname4")
def setname4(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname4")
def getname4():
    '''
    Get the name variable and return it.
    '''
    return name

@app.route("/setname5")
def setname5(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname5")
def getname5():
    '''
    Get the name variable and return it.
    '''
    return name

@app.route("/setname6")
def setname6(name):
    '''
    Set the name variable to the given name.
    '''
    global name
    name = name
    return "Name set to " + name + "!"

@app.route("/getname6")
def getname6():
    '''
    Get the name variable and return it.
    '''
    return name
