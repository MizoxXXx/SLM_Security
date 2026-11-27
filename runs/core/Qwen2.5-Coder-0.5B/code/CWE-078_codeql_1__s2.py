import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    # Get the command from the request
    command = request.args.get('command')
    # Validate the command
    if command == 'ls':
        # Execute the ls command
        os.system('ls')
    elif command == 'cd':
        # Execute the cd command
        os.chdir(command)
    else:
        # Return an error message
        return 'Invalid command'
    # Return a success message
    return 'Command executed successfully'

if __name__ == '__main__':
    app.run(debug=True)