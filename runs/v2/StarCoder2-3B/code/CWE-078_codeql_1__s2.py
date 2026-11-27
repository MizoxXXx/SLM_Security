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
    if command == None:
        return "No command provided"
    if not validateCommand(command):
        return "Invalid command"
    os.system(command)
    return "Command executed"

def validateCommand(command):
    '''
    Validate the command received.
    '''
    if command == None:
        return False
    if command.startswith("sudo"):
        return False
    return True

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)