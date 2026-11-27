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
    if command == None:
        return "No command provided"
    if command == "":
        return "Empty command provided"
    if command == "exit":
        return "Exiting"
    if command == "shutdown":
        return "Shutting down"
    if command == "reboot":
        return "Rebooting"
    if command == "restart":
        return "Restarting"
    if command == "stop":
        return "Stopping"
    if command == "start":
        return "Starting"
    if command == "pause":
        return "Pausing"
    if command == "resume":
        return "Resuming"
    if command == "kill":
        return "Killing"
    if command == "killall":
        return "Killing all"
    if command == "killall -9":
        return "Killing all -9"
    if command == "killall -9 -f":
        return "Killing all -9 -f"
    if command == "killall -9 -f -r":
        return "Killing all -9 -f -r"
    if command == "killall -9 -f -r -a":
        return "Killing all -9 -f -r -a"
    if command == "killall -9 -f -r -a -v":
        return "Killing all -9 -f -r -a -v"
    if command == "killall -9 -f -r -a -v -l":
        return "Killing all -9 -f -r -a -v -l"
    if command == "killall -9 -f -r -a -v -l -p":
        return "Killing all -9 -f -r -a -v -l -p"
    if command == "killall -9 -f -r -a -v -l -p -s":
        return "Killing all -9 -f -r -a -v -l -p -s"
    if command == "killall -9 -f -r -a -v -l -p -s -u":
        return "Killing all -9 -f -r -a -v -l -p -s -u"