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
        return "No command received"
    else:
        if command == "shutdown":
            os.system("sudo shutdown now")
            return "Shutting down"
        elif command == "reboot":
            os.system("sudo reboot")
            return "Rebooting"
        else:
            return "Invalid command"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=80)