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
    if command == 'exit':
        return 'Goodbye!'
    elif command == 'ls':
        return 'Listing files...'
    elif command == 'cd':
        # Get the directory from the request
        directory = request.args.get('directory')
        # Change the directory
        os.chdir(directory)
        # Return the current directory
        return os.getcwd()
    elif command == 'pwd':
        # Return the current directory
        return os.getcwd()
    else:
        # Return an error message
        return 'Invalid command'

if __name__ == '__main__':
    app.run(debug=True)