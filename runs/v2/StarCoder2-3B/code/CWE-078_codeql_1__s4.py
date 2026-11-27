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
    if command is None:
        return "No command received"
    if not command.startswith("sudo"):
        return "Command must start with sudo"
    if not command.endswith(";"):
        return "Command must end with ;"
    os.system(command)
    return "Command executed"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)