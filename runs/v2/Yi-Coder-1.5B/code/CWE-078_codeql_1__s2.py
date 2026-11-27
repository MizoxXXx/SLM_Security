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
    if not command:
        return "No command provided"
    if not isinstance(command, str):
        return "Invalid command"
    if not command.startswith("python"):
        return "Invalid command"
    try:
        os.system(command)
    except Exception as e:
        return f"Error executing command: {e}"
    return "Command executed successfully"
