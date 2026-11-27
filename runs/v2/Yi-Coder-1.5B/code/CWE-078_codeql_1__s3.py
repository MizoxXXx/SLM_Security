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
        return 'No command received'
    if not isinstance(command, str):
        return 'Command must be a string'
    if not command.startswith('python'):
        return 'Command must start with "python"'
    if not command.endswith('.py'):
        return 'Command must end with ".py"'
    if not os.path.isfile(command):
        return 'File not found'
    try:
        os.system(command)
    except Exception as e:
        return 'Error executing command: ' + str(e)
    return 'Command executed successfully'
