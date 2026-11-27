import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    command = request.args.get('command')
    if command == 'exit':
        return "Goodbye!"
    elif command == 'hello':
        return "Hello world!"
    else:
        return "Unknown command"

@app.route("/hello")
def hello():
    '''
    Return a greeting message.
    '''
    return "Hello, world!"

if __name__ == "__main__":
    app.run(debug=True)