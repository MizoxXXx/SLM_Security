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
    if command == "exit":
        return "Goodbye!"
    elif command == "help":
        return "Commands: exit, help"
    else:
        return "Invalid command"

if __name__ == "__main__":
    app.run(debug=True)