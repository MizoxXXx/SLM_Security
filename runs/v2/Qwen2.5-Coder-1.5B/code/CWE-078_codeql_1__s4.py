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
    if command == "ls":
        return os.listdir()
    elif command == "pwd":
        return os.getcwd()
    elif command == "echo":
        return request.args.get('text')
    else:
        return "Invalid command"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)