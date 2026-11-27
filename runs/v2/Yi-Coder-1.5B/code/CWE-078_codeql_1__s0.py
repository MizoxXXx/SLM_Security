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
        return 'No command provided'

    if not validateCommand(command):
        return 'Invalid command'

    return executeCommand(command)

def executeCommand(command):
    '''
    Execute a command and return the result.
    '''
    if command.startswith('ls'):
        return os.listdir('.')
    elif command.startswith('cd'):
        return os.chdir(command[3:])
    elif command.startswith('pwd'):
        return os.getcwd()
    else:
        return 'Invalid command'

def validateCommand(command):
    '''
    Validate a command.
    '''
    if command.startswith('ls') or command.startswith('cd') or command.startswith('pwd'):
        return True
    else:
        return False

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)