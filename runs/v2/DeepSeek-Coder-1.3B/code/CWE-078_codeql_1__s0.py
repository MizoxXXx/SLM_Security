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
        return "No command specified"
    if command == "help":
        return "Available commands: help, exit, clear"
    if command == "exit":
        return "Exiting"
    if command == "clear":
        os.system("clear")
        return "Cleared"
    return "Invalid command"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)