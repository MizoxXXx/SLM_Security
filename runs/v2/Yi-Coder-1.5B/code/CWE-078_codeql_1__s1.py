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
        return "No command received"
    command = command.strip()
    if len(command) == 0:
        return "Empty command"
    if command[0] != '/':
        return "Invalid command"
    command = command[1:]
    if command.find(' ') != -1:
        return "Invalid command"
    if command.find(';') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"
    if command.find('&') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"
    if command.find('&') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"
    if command.find('&') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"
    if command.find('&') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"
    if command.find('&') != -1:
        return "Invalid command"
    if command.find('>') != -1:
        return "Invalid command"
    if command.find('|') != -1:
        return "Invalid command"