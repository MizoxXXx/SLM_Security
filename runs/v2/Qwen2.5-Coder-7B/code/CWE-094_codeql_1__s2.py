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
    if first_name:
        first_name = base64.b64decode(first_name).decode("utf-8")
        setname(first_name)
    return "Code executed successfully!"

def setname(name):
    '''
    Set the name variable to the given name.
    '''
    name = name
    return name

if __name__ == "__main__":
    app.run()