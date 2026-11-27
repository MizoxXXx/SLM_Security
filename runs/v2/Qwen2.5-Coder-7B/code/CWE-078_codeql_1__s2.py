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
    if validateCommand(command):
        os.system(command)
        return "Command executed successfully"
    else:
        return "Invalid command"

def validateCommand(command):
    '''
    Validate the command to prevent command injection attacks.
    '''
    # Add your validation logic here
    # For example, you can check if the command contains any suspicious characters
    # or if it is a valid command for your application
    # Return True if the command is valid, False otherwise
    return True

if __name__ == "__main__":
    app.run()