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
        return "No command provided"
    if command == "exit":
        return "Exiting"
    if command == "clear":
        os.system("clear")
    else:
        os.system(command)
    return "Executed command"

if __name__ == "__main__":
    app.run(debug=True)