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
        return "No command given"
    elif command == "shutdown":
        os.system("shutdown -h now")
    elif command == "restart":
        os.system("shutdown -r now")
    else:
        return "Command not recognized"
    return "Command executed"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)