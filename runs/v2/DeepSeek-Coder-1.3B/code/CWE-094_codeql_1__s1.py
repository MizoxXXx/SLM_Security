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
    decoded_first_name = base64.b64decode(first_name)
    setname(decoded_first_name)
    return "Hello " + decoded_first_name.decode()

def setname(name):
    '''
    Set the name to the name passed in as an argument.
    '''
    global name
    name = name

@app.route("/getname")
def get_name():
    '''
    Return the name as a response.
    '''
    return name

if __name__ == "__main__":
    app.run(debug=True)