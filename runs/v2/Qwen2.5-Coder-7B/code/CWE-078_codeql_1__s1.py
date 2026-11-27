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
    if command == None:
        return "No command specified"
    if not validateCommand(command):
        return "Invalid command"
    return execute(command)

def validateCommand(command):
    '''
    Validate a command to make sure it is safe to execute.
    '''
    if command == None:
        return False