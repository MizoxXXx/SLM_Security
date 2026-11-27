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
    return "Hello, {}!".format(decoded_first_name)

def setname(first_name):
    '''
    Set the name of the user to the first_name argument.
    '''
    print("Setting name to {}".format(first_name))

if __name__ == "__main__":
    app.run(debug=True)