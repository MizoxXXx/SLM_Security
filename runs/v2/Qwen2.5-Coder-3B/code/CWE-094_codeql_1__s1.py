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
    first_name = base64.b64decode(first_name)
    setname(first_name)
    return "Done"

def setname(first_name):
    '''
    Set the name of the user to the first_name argument.
    '''
    global name
    name = first_name

@app.route("/getname")
def getname():
    '''
    Return the name of the user.
    '''
    return name

if __name__ == "__main__":
    app.run(debug=True)