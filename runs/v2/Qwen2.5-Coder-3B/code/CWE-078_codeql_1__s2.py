import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    # Get the command from the post request
    command = request.args.get('command')
    # Validate the command
    if validateCommand(command):
        # Execute the command
        os.system(command)
        # Return a success message
        return "Command executed successfully"
    else:
        # Return an error message
        return "Invalid command"

def validateCommand(command):
    '''
    Validate a command by checking if it is a valid command.
    '''
    # Check if the command is a valid command
    if command == "ls":
        return True
    else:
        return False